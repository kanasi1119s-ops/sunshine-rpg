#!/usr/bin/env python3
# U18-13「Priceless」（仮。曲名＝値段がつけられない。3つの案から、2027-01-02 17:55 に人間が「1」と選んだ）— 重音テト（英語音源）。124・ロ短調 →（せりで半音ずつ3回上がって）→ ニ短調 → ニ長調
# 2027-01-02 17:34 人間「レディ・ガガみたいな曲を作りましょ」
#   入れるもの（作り方だけ。旋律・和音の並び・歌詞・題・お話は、どの曲からも取らない）: 4つ打ち・ギターの代わりに、ギターアンプで歪ませたシンセ・低く話すAメロ・2つの強いフック（サビと、かけ声）・語りの役がらの声・何重にも重ねた声・裏拍のハイハット・1拍めを弱く 2拍め（4拍め）を強くするスネア
# ひと言: 有名になりたくて、悪魔の質屋へ たましいを売りに行ったら、高すぎて、だれにも買えなかった女の子の歌
# この曲だけの決まり:
#   ①「soul」の1語の中で、声が1オクターブ跳ぶ（たましいが、体から飛び出す）。さいごのサビでは、上から下へ帰ってくる
#   ② せりの場面は、値段が上がるたびに、曲ぜんたいが半音ずつ上がる（ロ → ハ → 嬰ハ → ニ）。上がったまま、もどらない
#   ③ サビは3回とも同じ旋律で、歌う人が変わる: 売りたいわたし → 買いたい悪魔たち → 売らないわたし。歌詞の意味が、ひっくり返る
#   ④ はじめに小さく（胸の中から、こもって）鳴るオルゴールは、たましいの鼻歌＝サビの旋律。さいごに、歌とオルゴールが、はじめて いっしょに鳴る（長調で）
#   ⑤ gold・sold の所だけ、悪魔の和音（♭II）。「going twice」は、悪魔の音程（3つの全音）で跳ぶ。さいごのサビと かけ声では、どちらも消えて、ふつうの和音・きれいな5度になる（さいごの「twice」は、家の和音 ニ に着く）
#   ⑥ 木づち（せりの「カン！」）は、「going twice」のあとに必ず鳴る。さいごの1回だけ鳴らず、代わりに、店のドアのベルが鳴る（売れなかったから）
#   ⑦ はかり＝scale（音階）。「He laid it on a silver scale」は8文字で、音階の8つの音を、下から上まで。「He put the cup of tea back down」も8文字で、上から下まで。「Down the stairs, below the bar」は、1段ずつ下りる
# 使わないもの: 曲名の言葉・手拍子・ジャズ・上がっていく効果音・フルートの音・息の音・歌をなぞるリード
# 使い方: python3 u18_13_priceless.py sing [voc…] | fx | render [パート…] | mix 出力.flac | scenes 曲.flac | loo 場面 | clash。ONLY=場面,場面
from pk_lib import *
TITLE = "Priceless（仮）"; BPM = 124; SEED = 1813
SC = [("扉", 4), ("前奏", 8), ("店", 12), ("売りたい", 8), ("サビ1", 16), ("かけ声1", 8), ("はかり", 12), ("せり", 12), ("サビ2", 16), ("ささやき", 4), ("たましい", 10), ("いや", 2), ("サビ3", 16), ("かけ声2", 8), ("外", 10)]
ONLY = os.environ.get("ONLY", ""); SC = [x for x in SC if x[0] in ONLY.split(",")] if ONLY else SC
KIND = {"扉": "intro", "前奏": "drop", "店": "verse", "売りたい": "pre", "サビ1": "chorus", "かけ声1": "drop", "はかり": "verse", "せり": "pre", "サビ2": "chorus", "ささやき": "bridge", "たましい": "bridge", "いや": "bridge", "サビ3": "chorus", "かけ声2": "drop", "外": "bridge"}
k = Kit(BPM, SC, KIND, os.environ.get("WORK") or "/tmp/song1813" + (f"o{len(ONLY)}" if ONLY else ""), seed=SEED, tail=4.0); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z; nm = songvoc.nm; ON = lambda n: n in AT
# ============ 和音 ============
CHD = {"扉": "Bm | Bm | Bm | Bm", "前奏": "B5 | C5 B5 | B5 B5 B5 C5 | C5 B5 | B5 | C5 B5 | B5 B5 B5 C5 | B5",
       "店": "Bm7 | Bm7 | Bm7 | F#m7 | Bm7 | G6 | Em9 | Em7 D/F# | C/B | C/B | Bm7 C/B | F#7", "売りたい": "Gmaj7 | A | Bm7 | D/F# | Em9 | A | G6 A | F#7",
       "サビ1": "Bm7 | Gmaj7 | Em9 | F#7 | Dmaj7 | Cmaj7 | Em7 | F#7sus4 F#7 | Bm7 | Gmaj7 | Em9 | A13 | Dmaj7 | Cmaj7 | C#m7b5 F#7 | Bm7", "かけ声1": "B5 B5 B5 C5 | C5 B5 | B5 B5 B5 C5 | C5 B5 | B5 B5 B5 C5 | C5 B5 | B5 B5 B5 C5 | F#7",
       "はかり": "Bm7 | Bm7 | Em7 | G6 | Bm7 | D | Gmaj7 | Em7 | Bm7 | Bm7 | Bm7 C/B | F#7", "せり": "Bm | Bm7/A | Gmaj7 | D/F# | Cm | Eb/Bb | Abmaj7 | Eb/G | C#m | C#m7/B | Amaj7 | A7",
       "サビ2": "Dm7 | Bbmaj7 | Gm9 | A7 | Fmaj7 | Ebmaj7 | Gm7 | A7sus4 A7 | Dm7 | Bbmaj7 | Gm9 | C13 | Fmaj7 | Ebmaj7 | Em7b5 A7 | Dm7", "ささやき": "Dm9 | Fmaj9 | Gm9 | Bbmaj9",
       "たましい": "Bbmaj9 | F/A | Gm9 | Dm7 | Bbmaj9 | C | F/A | Gm7 | Bbmaj9 | Bbmaj9", "いや": "D5 | D5",
       "サビ3": "Bbmaj7 | F/A | Gm9 | C | F | Bbmaj7 | Gm7 | A7sus4 A7 | Bbmaj7 | Dm7 | Gm9 | C | F/A | Bbmaj7 | Gm9 A7 | D", "かけ声2": "G5 C5 G5 D5 | Bb5 D5 | G5 C5 G5 D5 | Bb5 D5 | G5 C5 G5 D5 | Bb5 D5 | G5 C5 G5 D5 | D5",
       "外": "Dadd9 | Bm7 | Gmaj7 | D/A | Dmaj7 | Em7 | Gmaj7 | D/A A7sus4 | Dadd9 | Dadd9"}
k.chords({n: c for n, c in CHD.items() if ON(n)})
# ============ 歌（英語）。音名＋音節（読むためだけ）＋拍。発音は、下の WORDS から順番に当てる ============
R8 = lambda n: " | ".join(["r4"] * n)
GO = "F#4go.75 F#4ing.25 B4once1 F#4go.75 F#4ing.25 C5twice.5 r.5"; HU = "B4nev.5 A4er.25 G4used.75 F#4and.5 G4ver.5 F#4y.25 D4nice.25 B3~.5 r.5"      # かけ声。「once」は4度、「twice」は悪魔の音程（3つの全音）で跳ぶ
GO2 = "G4go.75 G4ing.25 C5once1 G4go.75 G4ing.25 D5twice.5 r.5"; HU2 = "D5black.5 C5and.25 Bb4blue.75 A4and.5 Bb4ver.5 A4y.25 F4nice.25 D4~.5 r.5"      # さいごは、きれいな5度
SING = {
    "前奏": f"r4 | r4 | {GO} | {HU} | r4 | r4 | {GO} | r4",
    "店": "r.5 A4down.5 G4the.5 F#4stairs1 r.5 E4be.5 D4low.5 | D4~.5 C#4the.5 B3bar1.5 r1.5 | r.5 D4a.5 F#4lit.5 F#4tle.5 A4bell1 r1 | r.5 D4a.5 F#4vel.5 F#4vet.5 E4room1.5 r.5 | "
          "r.5 D4a.5 A4sail.75 G4ors.5 F#4sleep1 r.25 E4in.5 | F#4side1 E4a.5 D4jar1.5 r1 | r.5 D4some.5 F#4bod.25 E4ys.75 F#4hon.75 G4ey.5 B4moon.75 | r.5 A4in.25 F#4a.5 D4box1.75 r1 | "
          "r.5 E4the.5 E4dev.75 E4il.5 G4made.75 E4a.5 E4cup.5 | E4~.25 D4of.5 E4tea1.5 r1.75 | r.5 D4and.5 F#4said1 r2 | r4",
    "売りたい": "r.5 D4its.25 G4not.5 F#4worth.5 G4much.75 D4i.5 E4said1 | D4its.5 A4small1.75 r1.75 | r.5 D4a.25 B4lit.5 A4tle.25 F#4sad1 D4a.5 B4lit.5 A4tle.5 | D5loud2 r2 | "
               "r.25 D4but.25 B4make.75 A4me.25 G4big1 F#4and.5 A4make.5 B4me.5 | C#5tall2 r2 | r.25 B4and.25 D5put.75 C#5my.25 B4name.75 A4a.25 C#5bove.75 B4the.25 A#4crowd.5 | A#4~1.5 r2.5",
    "サビ1": "D4take.75 C#4my.25 B3soul.5 B4~1.5 A4my.5 G4lit.25 F#4tle.25 | G4soul.5 F#4~2 r1.5 | r.25 F#4i.25 G4nev.75 F#4er.25 E4use.75 D4it.25 F#4an.5 E4y.5 C#4way.5 | C#4~1.5 r2.5 | "
             "D4write.75 E4my.25 F#4name.75 G4in.25 A4lights1 G4of.5 B4gold.5 | B4~2 r2 | r.25 B4and.25 A4you.5 G4can.5 F#4take.75 E4it.25 D4all.5 C#4a.5 F#4way.5 | F#4~2 A#4~1.5 r.5 | "
             "D4take.75 C#4my.25 B3soul.5 B4~1.5 A4my.5 B4noi.25 C#5sy.25 | D5soul2.5 r1.5 | r.25 B4it.25 B4on.5 A4ly.25 G4keeps.75 F#4me.25 G4up.75 A4at.5 C#5night.5 | C#5~2 r2 | "
             "D5say1 C#5the.25 B4word1 A4and.25 A4ill.5 G4be.5 B4sold.5 | B4~1 G4~1.5 r1.5 | G4some.5 G4bod.25 F#4y.25 E4look1 D4at.25 C#4me.75 C#4to.5 B3night.5 | B3~2 r2",
    "かけ声1": f"{GO} | {HU} | {GO} | r4 | {GO} | {HU} | {GO} | r4",
    "はかり": "B3he.25 C#4laid.5 D4it.25 E4on.5 F#4a.25 G4sil.5 A4ver.25 B4scale1.5 | r4 | r.25 F#4the.25 B4nee.5 A4dle.25 F#4went.5 B4a.25 D5round.75 B4a.25 D5gain1 | r4 | "
              "r.5 D4and.25 F#4ev.5 F#4ery.25 G4can.75 F#4dle.5 E4turned1 E4to.25 | F#4see1.5 r2.5 | r.5 D4the.25 F#4lights.75 F#4went.25 G4out.75 E4all.5 F#4o.5 E4ver.5 | D4town2 r2 | "
              "B4he.25 A4put.5 G4the.25 F#4cup.5 E4of.25 D4tea.5 C#4back.25 B3down1.5 | r4 | r.5 D4and.5 F#4said1 r2 | r4",
    "せり": "r.5 F#4a.25 B4gold.5 B4en.25 B4ring.75 r.25 D4said.5 E4some.5 D4one.5 | D4at.25 D4the.25 F#4back1.5 r2 | r.5 F#4no.5 B4no1 r.25 B4ill.25 D5give.5 C#5that.25 B4girl.75 | A4the.5 D5moon2 r1.5 | "
            "r.5 G4the.5 C5moon1 r.25 C5and.25 Eb5ev.5 D5ery.25 C5sin.75 | Bb4gle.5 Eb5star2 r1.5 | r.25 C5and.25 C5ill.5 Eb5throw.75 D5in.25 C5the.5 D5month1 Bb4of.5 | Eb5june2.5 r1.5 | "
            "r.5 G#4a.5 C#5hun.75 B4dred.25 C#5songs1.5 r.5 | r.5 G#4a.5 E5hun.75 D#5dred.25 C#5more1.5 r.5 | r.5 C#5ill.25 E5give.5 D#5the.25 C#5sea1 C#5and.25 D#5all.5 C#5the.25 E5shore.5 | E5~1.5 r2.5",
    "サビ2": "F4give.5 F4us.5 E4your.5 D4soul.25 D5~1.25 C5your.5 Bb4lit.25 A4tle.25 | Bb4soul.5 A4~2 r1.5 | r.25 A4you.25 Bb4nev.75 A4er.25 G4use.75 F4it.25 A4an.5 G4y.5 E4way.5 | E4~1.5 r2 F4well.5 | "
             "F4write.75 G4your.25 A4name.75 Bb4in.25 C5lights1 Bb4of.5 D5gold.5 | D5~2 r2 | r.25 D5and.25 C5we.5 Bb4will.5 A4take.75 G4it.25 F4all.5 E4a.5 A4way.5 | A4~2 C#5~1.5 r.5 | "
             "F4give.5 F4us.5 E4your.5 D4soul.25 D5~1.25 C5your.5 D5love.25 E5ly.25 | F5soul2.5 r1.5 | r.25 D5youll.25 D5nev.5 C5er.25 Bb4cry.75 A4a.25 Bb4gain.75 C5at.5 E5night.5 | E5~2 r2 | "
             "F5say1 E5the.25 D5word1 C5and.25 C5youll.5 Bb4be.5 D5sold.5 | D5~1 Bb4~1.5 r1.5 | Bb4ev.5 Bb4ery.25 A4bod.5 A4y.25 G4loves1 F4you.5 E4to.5 D4night.5 | D4~2 r2",
    "ささやき": "r.5 D4then.25 F4some.5 F4bod.25 E4y.5 D4said.75 F4from.5 E4the.25 D4dark.5 | D4~1.5 r2.5 | r.5 A4ill.25 A4give.5 A4you.25 Bb4some.75 A4bod.5 G4y.25 F4who1 | A4stays3 r1",
    "たましい": "r1 F4and.5 G4on.5 A4the.5 C5scale1.5 | A4so.5 G4small1.5 r.5 F4so.5 A4bright1 | A4~.5 r.5 F4it.5 Bb4sang1 A4the.5 G4song1 | F4it.5 G4al.5 F4ways.5 D4does1.5 r1 | "
               "r.5 D4the.5 A4same.75 G4one.75 A4keeps1 G4me.5 | F4up.5 E4at.5 G4night2 r1 | r.5 F4it.5 C5nev.75 Bb4er.25 A4left1 G4me1 | r.5 D4not.5 F4e.5 F4ven.5 G4once2 | r1 D4and.5 E4i1 F4said1.5 | r4",
    "いや": "D4no1.5 r2.5 | r4",
    "サビ3": "F4no.75 E4my.25 D5soul.75 D4~1.25 F4my.5 G4lit.25 A4tle.25 | Bb4soul.5 A4~2 r1.5 | r.25 A4i.25 Bb4might.75 A4be.25 G4us.75 F4ing.25 A4it.5 G4to.5 E4day.5 | E4~1.5 r2.5 | "
             "F4you.25 F4keep.5 G4the.25 A4moon.75 Bb4you.25 C5keep1 Bb4the.5 D5gold.5 | D5~2 r2 | r.25 D5i.25 C5think.5 Bb4ill.5 A4keep.75 G4it.25 F4an.5 E4y.5 A4way.5 | A4~2 C#5~1.5 r.5 | "
             "F4no.75 E4my.25 D5soul.75 D4~1.25 A4my.5 C5noi.25 D5sy.25 | F5soul2.5 r1.5 | r.25 D5it.25 D5kept.5 C5me.25 Bb4com.75 A4pa.25 Bb4ny.75 C5at.5 E5night.5 | E5~2 r2 | "
             "F5things1 E5that.25 D5nev1 C5er.25 C5can.5 Bb4be.5 D5sold.5 | D5~1 Bb4~1.5 r1.5 | Bb4are.25 Bb4com.5 A4ing.25 A4home1 G4with.25 A4me.75 A4to.5 D5night.5 | D5~3 r1",
    "かけ声2": f"{GO2} | {HU2} | {GO2} | r4 | {GO2} | {HU2} | G4go.75 G4ing.25 C5once1 G4go.75 G4ing.25 D5twice1 | r4",
    "外": "r.5 F#4the.25 A4dev.75 F#4il.5 E4bowed1.5 r.5 | r.5 D4and.5 F#4held1 E4the.5 D4door1.5 | r.5 D4the.5 F#4bell1 F#4rang.5 A4once1.5 | r.5 G4i.5 F#4saw1 E4the.5 A4sky1.5 | "
          "r.5 F#4ive.5 A4nev.75 G4er.25 F#4been1 E4so1 | B4rich1.5 A4be.5 G4fore1.5 r.5 | r.5 D4my.5 F#4soul1 E4was.5 F#4sing.75 E4ing.75 | r.5 G4so.5 F#4was1 D4i2 | r4 | r4"}
DEV = {"店": R8(10) + " | r2 B3what.5 C4do.25 C4you.25 D4have.75 C4for.25 | B3me1 A#3~1 r2", "はかり": R8(10) + " | r2 F#4where.75 E4did.25 D4you.5 C4get.5 | C#4this.5 B3one.75 A#3~1.25 r1.5"}      # 悪魔の声
for n in SC:
    if n[0] not in SING: SING[n[0]] = R8(n[1])
G_ = "Going once going twice"; H_U = "Never used and very nice"; H_B = "Black and blue and very nice"
WORDS = {"前奏": f"{G_} | {H_U} | {G_}", "店": "Down the stairs below the bar | A little bell a velvet room | A sailor's sleep inside a jar | Somebody's honeymoon in a box | The devil made a cup of tea | And said",
    "売りたい": "It's not worth much I said | it's small | A little sad a little loud | But make me big and make me tall | And put my name above the crowd",
    "サビ1": "Take my soul my little soul | I never use it anyway | Write my name in lights of gold | And you can take it all away | Take my soul my noisy soul | It only keeps me up at night | Say the word and I'll be sold | Somebody look at me tonight",
    "かけ声1": f"{G_} | {H_U} | {G_} | {G_} | {H_U} | {G_}",
    "はかり": "He laid it on a silver scale | The needle went around again | And every candle turned to see | The lights went out all over town | He put the cup of tea back down | And said",
    "せり": "A golden ring said someone at the back | No no I'll give that girl the moon | The moon and every single star | And I'll throw in the month of June | A hundred songs | A hundred more | I'll give the sea and all the shore",
    "サビ2": "Give us your soul your little soul | You never use it anyway | We'll write your name in lights of gold | And we will take it all away | Give us your soul your lovely soul | You'll never cry again at night | Say the word and you'll be sold | Everybody loves you tonight",
    "ささやき": "Then somebody said from the dark | I'll give you somebody who stays", "たましい": "And on the scale so small so bright | It sang the song it always does | The same one keeps me up at night | It never left me not even once | And I said", "いや": "No",
    "サビ3": "No my soul my little soul | I might be using it today | You keep the moon you keep the gold | I think I'll keep it anyway | No my soul my noisy soul | It kept me company at night | Things that never can be sold | Are coming home with me tonight",
    "かけ声2": f"{G_} | {H_B} | {G_} | {G_} | {H_B} | {G_}", "外": "The devil bowed and held the door | The bell rang once I saw the sky | I've never been so rich before | My soul was singing so was I"}
DWORDS = {"店": "What do you have for me", "はかり": "Where did you get this one"}
PH = {}      # 単語 → 音節ごとの発音（記号は tools/singer/sing_en.py）。強く言う t・p・k は、息をまぜる（t.h）
for x in """a:@ bar:b.A.r full:f.U.l inside:I.n|s.aI.d made:m.eI.d nothing:n.V|T.I.N around:@|r.aU.n.d close:k.l.oU.s town:t.h.aU.n over:oU|v.3 cry:k.r.aI again:@|g.E.n everybody:E.v|r.i|b.A|d.i loves:l.V.v.z sang:s.{.N song:s.O.N does:d.V.z rang:r.{.N black:b.l.{.k above:@|b.V.v all:O.l always:O.l|w.eI.z and:{.n anyway:E.n|i|w.eI are:A.r at:{.t awake:@|w.eI.k away:@|w.eI back:b.{.k badly:b.{.d|l.i be:b.i been:b.I.n before:b.I|f.O.r bell:b.E.l below:b.I|l.oU blue:b.l.u bowed:b.aU.d box:b.A.k.s bright:b.r.aI.t bruised:b.r.u.z.d but:b.V.t buy:b.aI by:b.aI can:k.{.n can't:k.{.n.t candles:k.{.n|d.@.l.z carry:k.E.r|i coming:k.V.m|I.N company:k.V.m|p.@|n.i crowd:k.r.aU.d crown:k.r.aU.n cup:k.V.p dark:d.A.r.k devil:d.E|v.@.l did:d.I.d do:d.u door:d.O.r down:d.aU.n even:i|v.@.n every:E.v|r.i feet:f.i.t for:f.O.r from:f.r.V.m get:g.E.t girl:g.3.l give:g.I.v going:g.oU|I.N gold:g.oU.l.d hang:h.{.N hardly:h.A.r.d|l.i have:h.{.v he:h.i head:h.E.d held:h.E.l.d his:h.I.z holds:h.oU.l.d.z home:h.oU.m honeymoon:h.V|n.i|m.u.n hummed:h.V.m.d hums:h.V.m.z i:aI i'll:aI.l i've:aI.v in:I.n isn't:I|z.@.n it:I.t it's:I.t.s jar:dZ.A.r june:dZ.u.n keep:k.i.p keeps:k.i.p.s kept:k.E.p.t kind:k.aI.n.d leaned:l.i.n.d left:l.{.f.t lie:l.aI lights:l.aI.t.s little:l.I|t.@.l look:l.U.k looks:l.U.k.s loud:l.aU.d lovely:l.V.v|l.i make:m.eI.k me:m.i might:m.aI.t month:m.V.n.T moon:m.u.n more:m.O.r much:m.V.tS my:m.aI name:n.eI.m needle:n.i|d.@.l never:n.E|v.3 nice:n.aI.s night:n.aI.t no:n.oU noisy:n.OI|z.i not:n.A.t of:@.v on:A.n once:w.V.n.s one:w.V.n only:oU.n|l.i out:aU.t owns:oU.n.z poured:p.O.r.d put:p.U.t rich:r.I.tS room:r.u.m sad:s.{.d said:s.E.d sailor's:s.eI|l.3.z say:s.eI scale:s.k.eI.l sea:s.i see:s.i shook:S.U.k shore:S.O.r silver:s.I.l|v.3 sky:s.k.aI sleep:s.l.i.p small:s.m.O.l so:s.oU sold:s.oU.l.d somebody:s.V.m|b.A|d.i someone:s.V.m|w.V.n someone's:s.V.m|w.V.n.z soul:s.oU.l spun:s.p.V.n stairs:s.t.E.r.z star:s.t.A.r stays:s.t.eI.z street:s.t.r.i.t streetlights:s.t.r.i.t|l.aI.t.s take:t.eI.k turned:t.3.n.d laid:l.eI.d worth:w.3.T golden:g.oU.l|d.@.n ring:r.I.N single:s.I.N|g.@.l hundred:h.V.n|d.r.@.d songs:s.O.N.z big:b.I.g same:s.eI.m saw:s.O singing:s.I.N|I.N candle:k.{.n|d.@.l somebody's:s.V.m|b.A|d.i.z tall:t.h.O.l tea:t.h.i ten:t.E.n than:D.{.n that:D.{.t the:D.@ then:D.E.n things:T.I.N.z think:T.I.N.k this:D.I.s thousand:T.aU|z.@.n.d throw:T.r.oU ting:t.h.I.N to:t.u today:t.@|d.eI tonight:t.@|n.aI.t too:t.h.u tune:t.h.u.n twice:t.w.aI.s up:V.p us:V.s use:j.u.z used:j.u.z.d using:j.u|z.I.N velvet:v.E.l|v.@.t very:v.E.r|i was:w.V.z we:w.i we'll:w.i.l went:w.E.n.t what:w.V.t where:w.E.r whispered:w.I.s|p.3.d who:h.u whole:h.oU.l will:w.I.l with:w.I.T word:w.3.d world:w.3.l.d write:r.aI.t years:j.I.r.z you:j.u you'll:j.u.l your:j.O.r""".split():
    a_, b_ = x.split(":", 1); PH[a_] = b_.split("|")
SAY = {"店": {0: dict(el=1.0), 1: dict(fm=1.1), 3: dict(fm=1.1), 4: dict(fm=1.1)}, "売りたい": {0: dict(fm=1.1), 2: dict(el=1.0), 4: dict(el=1.0)},
       "サビ1": {0: dict(el=1.0), 1: dict(el=1.0), 2: dict(el=1.0), 3: dict(w=dict(take="t.h.eI.k", can="k.h.{.n")), 4: dict(con=.72), 5: dict(el=1.0), 6: dict(con=.72)}, "はかり": {1: dict(el=1.0), 3: dict(fm=1.1), 4: dict(el=1.0)},
       "サビ2": {0: dict(fm=1.1), 2: dict(link=0), 5: dict(el=1.0), 6: dict(fm=1.1)}, "せり": {0: dict(con=.72), 1: dict(el=1.0), 2: dict(el=1.0), 3: dict(con=.72), 4: dict(el=1.0), 5: dict(el=1.0), 6: dict(con=.72)}, "ささやき": {0: dict(fm=1.1), 1: dict(con=.72)}, "たましい": {2: dict(fm=1.1)}, "サビ3": {4: dict(el=1.0), 5: dict(con=.72), 6: dict(el=1.0, w=dict(can="k.h.{.n")), 7: dict(el=1.0)},
       "外": {0: dict(el=1.0), 2: dict(fm=1.1)}}      # 行ごとの言い方（テイク選びの結果）。w＝単語の発音・link 0＝つなげずに言う・con＝子音の長さ・fm＝口の形・dr＝音程の線の深さ・el＝子音の多い所で前の短い音がゆずる量・cl＝はじける音の前に口を閉じる間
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
NOTES = sung_en(SING, WORDS); EMAP.sort(); DN = sung_en(DEV, DWORDS, False)
k.lead([e for e in NOTES])
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "notes":
    import collections; D_c = collections.Counter(round(e[1], 2) for e in NOTES); print(len(NOTES), "長さ", round(k.BARS * 4 * 60 / BPM, 1), "いちばん高い", nm(max(e[2] for e in NOTES)), "低い", nm(min(e[2] for e in NOTES)), "長さの種類", dict(D_c.most_common(9)))
    for q, L, p, w in NOTES:      # 和音の外の音で、長くのびるもの
        for c, a, z_ in [(k.at(x + .01), x, min(q + L, np.floor(x / 2 + 1e-6) * 2 + 2)) for x in np.arange(np.floor(q / 2) * 2, q + L - .01, 2)]:
            ov = min(q + L, z_) - max(q, a); C = pcs(c); bad = p % 12 not in C and any((p - x) % 12 in (1, 11) for x in C)
            if ov >= .74 and (p % 12 not in C): print("  ", int(q // 4), k.where(q + .01)[0], w, nm(p), c, round(ov, 2), "半音でぶつかる" if bad else "")
    sys.exit()
# <<伴奏
# ============ 楽器（rf・al・ab ＝ ギターアンプを通したシンセ。tools/prosound/ampsynth.py。この曲のために作った） ============
PEDAL = []
for n, p in dict(kt=17, kh=17, ki=128, st="steelsnare", nk="nakedsteel", gk="gospelsteel", rf="ampsaw", al="amplead", ab="ampbass", fb=39, hb=132, sub=36, wb=141, ss=79, hs=79, pc=115, pd=84, dp=85, cho=86, sp=82, gp=81, be=83, gl=101, wd=72, wk=100, mb="sf:kfb-music-box", ht=121, rfm="ampsaw", abm="ampbass", ktm=17).items(): s.use(n, p, **(dict(opt=dict(pump=0, close=1)) if n in ("ss", "hs") else dict(opt=dict(pump=0)) if n == "pc" else {}))
s.use("pn", 65, ped=PEDAL); s.use("fp", 67, ped=PEDAL)
for n_ in ("bs", "sm", "cr", "wl", "wr", "ol", "ld", "gs"): s.ev.setdefault(n_, [])
exec(compile(open(os.path.dirname(os.path.abspath(__file__)) + "/pk_parts.py").read(), "pk_parts.py", "exec")); [s.g.pop(n_, None) for n_ in ("sm", "cr", "wl", "wr", "ol", "ld")]; [s.ev.pop(n_, None) for n_ in ("bs", "sm", "cr", "wl", "wr", "ol", "ld", "gs")]
# ============ この曲の道具 ============
GV = []; BL = []; CUP = []; IM = []; LAT = []; SN_ = []
KD = [(x + 2) % 12 for x in (0, 2, 4, 5, 7, 9, 11)]; KF = [(x + 5) % 12 for x in (0, 2, 4, 5, 7, 9, 11)]; MA = (("maj7#11", "maj7"), ("9sus4", "7sus4"), ("7sus4", "7"), ("13", "9"), ("69", "6"), ("m7b5", "m7"))
def S1N(c):      # 曲1の弾き方を写す道具（song1_expr）が読める、和音の名前に
    for a, b in MA: c = c.replace(a, b)
    return re.sub(r"^([A-G][#b]?)5$", r"\1", c)
def S1(st, b, src, part, v=1.0, add=0, key=KF, lo=None, hi=None): src = [src] if isinstance(src, int) else src; s.s1(st, b, src, [" ".join(S1N(c) for c in k.cs(b + i)) for i in range(len(src))], key, part, v, add, lo, hi)      # 旭さんの曲1の弾き方（リズム・強さ・和音の中の役わり）だけを、この曲の和音に写す
def rif(b, spec, v=106, tr=0, g=.92, beat=0.0, st="rf", bs="ab", bv=-4, sb=True):      # 曲の顔のリフ。根音・5度・オクターブ（「'」のついた音は、1オクターブ跳ぶ＝たましいの節）。低音がいっしょに動く
    for q, d, n in spec_(spec):
        j = n.endswith("'"); m = n2m(n.rstrip("'")) + tr; v_ = v + (7 if j else 5 if q % 4 == 0 else -9 if d <= .25 else 0) + RG.normal(0, 2); x = b * 4 + beat + q + RG.normal(0, .002)
        for y in ((0, 12) if j else (0, 7, 12)): s.add(st, x, d * g, m + y, v_ - (4 if y else 0))
        if bs: s.add(bs, x, d * g, m - 12, v_ + bv); sb and d >= .4 and s.add("sub", x, d * g, m - 12, v_ - 16)
RA = "B2:.75 B2:.25 r:.5 D3:.5 C3:.5 B2:1 B2':.5"; RB = "C3:.75 C3:.25 r:.5 D3:.5 B2:1 A2:.25 A#2:.25 r:.5"; RC = "B2:.5 r:.25 B2:.25 r:.5 F#3:.25 E3:.25 D3:.5 C3:.5 B2:.5 B2':.5"; RD = "C3:.75 C3:.25 r:.5 G3:.5 F#3:.5 r:.25 E3:.25 D3:.25 C3:.25 B2:.3 r:.2"      # RD＝階段を下りる
RG_ = "r:1 B2:.42 r:1.58 C3:.46 r:.54"; RH = "C3:.6 r:.15 C3:.6 r:.15 D3:.42 r:.08 B2:.9 r:.1 B2:.5 r:.5"      # かけ声の小節: 「once」と「twice」の所だけで、全員が打つ ／「Never used …」は、歌と同じ刻み
GB = "r:.5 A1:.2 r:.05 A#1:.2 r:.05 B1:.45 r:1.05 A1:.2 r:.05 B1:.2 r:.05 C2:.46 r:.54"
def gav(beat, v=1.0): GV.append((beat, v))
def dr2(b, v=1.0, kit="kt", K=None, S=None, O=None, H=None, **q):      # キックとスネア（電子）＋鉄の胴のスネアを重ねる。ハイハットは、別の場所（kh）に置く
    K and dr(b, v, kit, K=K); S and (dr(b, v * .92, kit, S=S), dr(b, v, "st", S=S)); (O or H) and dr(b, v, "kh", **{a: c for a, c in (("O", O), ("H", H)) if c}); q and dr(b, v, kit, **q)
def fil3(b, v=1.0, kit="kt", half=1):      # 半小節を、3つずつに割って落とすフィル（half＝1 で、うしろの半分）
    p = "......" if half else ""; e = "" if half else "......"; dr(b, v, kit, S=p + "O..O.." + e, T1=p + ".o...." + e, T2=p + "..o..." + e, T3=p + "....O." + e, T4=p + ".....O" + e); dr(b, v, "st", S=p + "O..O.." + e)
def pw(b, pat, v=100, lo=40, st="rf", g=.9, oct_=True):      # 根音と5度の和音を、和音の名前から（サビの「ジャッ」）
    P = pat.replace(" ", ""); n = len(P)
    for i, c in enumerate(P):
        if c not in "Oo": continue
        L = 1
        while i + L < n and P[i + L] == "_": L += 1
        q = b * 4 + i * 4 / n; nm_ = k.at(q + 1e-6); r0, Q, _, _ = split_(nm_); r = lo + (r0 - lo) % 12; f = 6 if 7 not in Q and 6 in Q else 7
        for y in (0, f, 12) if oct_ and 11 not in Q else (0, f): s.add(st, q + RG.normal(0, .002), L * 4 / n * g, r + y, v + (6 if c == "O" else -8) - (4 if y else 0) + RG.normal(0, 2))
def bas(b, pat, v=104, sb="", g=.9, lo=None, st="ab"): k.bl(st, b, pat, v, gate=g, lo=lo); sb and k.bl("sub", b, sb, v - 14, gate=.96, lo=lo)
def glow(st, b, v, lo=55, hi=74, n=4, pat="O_______________", **o): ch(st, b, pat, v, lo, hi, n, 1.0, avoid=av_(b), **o)      # のばす和音（根音は低音にまかせる）
SCB = [59, 61, 62, 64, 66, 67, 69, 71, 73, 74, 76, 78, 79, 81, 83]      # ロ短調の音階（シ〜シ。さいごの2オクターブ）
def scl(b, st, idx, v=84, step=.25, beat=0.0, d=.22, up=0): [s.add(st, b * 4 + beat + i * step + RG.normal(0, .003), d, SCB[x] + up, v + (8 if i % 4 == 0 else 0) + RG.normal(0, 3)) for i, x in enumerate(idx) if x is not None]
# ============ 1. 扉（店のベル。階段の下から、くぐもった音楽がもれてくる＝次の場面の音を、床ごしに。1階ずつ下りるたびに、はっきりする。胸の中では、オルゴールが、たましいの鼻歌） ============
if ON("扉"):
    b0 = AT["扉"]; BL.append((b0 * 4 + .02, 1.0)); [rif(b0 + i, r_, 106, st="rfm", bs="abm", sb=False) for i, r_ in enumerate((RA, RB, RC, "C3:.75 C3:.25 r:.5 G3:.5 F#3:.5 r:1.5"))]
    for i in range(4): s.dr("ktm", b0 + i, K="O...O...O...O..." if i < 3 else "O...O...O.......", S="....O.......O..." if i < 3 else "....O...........")
    PN(b0, "r:1.5 D5:1.5 C#5:.5 B4:.5", 84, st="mb"); PN(b0 + 1, "B5:3 A5:1", 88, st="mb"); PN(b0 + 2, "G5:.5 F#5:.5 G5:1 F#5:2", 80, st="mb"); PN(b0 + 3, "r:1 D5:.75 C#5:.25 B4:1.5 r:.5", 76, st="mb"); LAT.append((b0 + 3) * 4 + 3.25)      # オルゴールは、半分の速さ
    [s.add("dp", b0 * 4, 14.6, m, 56) for m in (47, 54)]
# ============ 2. 前奏（ドアが開いて、いっせいに） ============
if ON("前奏"):
    b0 = AT["前奏"]; IM.append((b0 * 4, 35, 0)); [rif(b0 + i, r_, 108) for i, r_ in ((0, RA), (1, RB), (2, RG_), (3, RH), (4, RC), (5, RD), (6, RG_))]; [PN(b0 + i, GB, 98, st="ab") for i in (2, 6)]; [gav((b0 + i) * 4 + 3.5) for i in (2, 6)]
    for i in range(7):
        K_ = ("O...O...O...O...", "O...O...O.o.O...", "....O.......O...", "O..O..o.O...O...", "O...O...O...O...", "O...O...O.......", "....O.......O...")[i]; S_ = ("....o.......O...", "....o.....-oO...", "....O.......O...", "....O.......O...", "....o..-....O...", "....o...........", "....O.......O...")[i]
        dr2(b0 + i, 1.0, K=K_, S=S_, O=None if i in (0, 1, 2, 6) else ("..o...o...o...o." if i != 5 else "..o...o........."), H=("........x...x...", "x...x...x.x.x...", "..x.....x.x.....", "x...x...x...x...", "x.-.x.-.x.-.x.-.", "x.-.x.-.........", "..x.....x.x.....")[i])
    dr(b0 + 5, 1.0, "kt", S=".......O..o.", T1="........o...", T3=".........o.."); dr(b0 + 5, 1.0, "st", S=".......O..o."); s.hit("kt", b0 * 4, "C1", 112); s.hit("kt", (b0 + 4) * 4, "C2", 108)
    for i in (4, 5): ch("hs", b0 + i, "O_____o_O___O_O_" if i == 4 else "O_____o_O_......", 84, 59, 76, 3, .9)
    b = b0 + 7; dr2(b, 1.0, K="O...............", S="O..............."); rif(b, "B2:.45 r:3.55", 112); PN(b, "r:1.5 F#2:.45 r:.05 E2:.45 r:.05 D2:.45 r:.05 C#2:.45 r:.55", 96, st="ab"); dr(b, .8, "kh", H="......x...x.....")      # 低音が、階段を下りる
# ============ 3. 店（低く話す。低音が前に出て、ほかは、すき間にだけ） ============
if ON("店"):
    b0 = AT["店"]
    V_ = ("B1:.5 r:.25 B1:.25 r:.5 B2:.25 A2:.25 r:.5 F#1:.5 A1:.5 r:.5", "B1:.5 r:.25 B1:.25 r:.5 D2:.5 r:.25 C2:.25 B1:.5 r:.5 A1:.5", "B1:.5 r:.25 B1:.25 r:.5 B2:.25 A2:.25 r:.5 F#1:.5 A1:.25 B1:.25 r:.5", "F#1:.5 r:.25 F#1:.25 r:.5 F#2:.25 E2:.25 r:.5 C#2:.5 A1:.5 A#1:.5",
          "B1:.5 r:.25 B1:.25 r:.5 B2:.25 A2:.25 r:.5 D2:.5 F#1:.25 A1:.25 r:.5", "G1:.5 r:.25 G1:.25 r:.5 G2:.5 r:.25 F#2:.25 E2:.5 D2:.5 r:.5", "E2:.5 r:.25 E2:.25 r:.5 E2:.25 D2:.25 r:.5 B1:.5 G1:.5 r:.5", "E1:.75 B1:.25 E2:.5 r:.5 F#1:.5 r:.25 F#1:.25 A1:.5 D2:.5",
          "B1:1.25 r:.25 B1:.25 r:.25 B1:.5 r:.5 C2:.5 B1:.5", "B1:1.25 r:.25 B1:.25 r:.25 B1:.5 r:.5 D2:.25 C2:.25 B1:.5", "B1:.45 r:1.55 C2:.9 r:1.1", "r:3 F#1:.9 r:.1")
    for i, x in enumerate(V_): PN(b0 + i, x, 100 + (0 if i < 4 else 4), st="ab", g=.9); i in (4, 5, 6, 7, 8, 9) and PN(b0 + i, x, 80, st="sub", g=.95)
    for i in range(10):
        s.dr("kt", b0 + i, v=.92, K=("O...............", "O.........o.....", "O.....O...O.....", "O.....O...O..o..", "O.....O...O.....", "O..o..O...O.....", "O.....O...O.....", "O..o..O.O...O...", "O.......o.......", "O.......o.......")[i], SS="....O.......O..." if i < 8 else ".")
        2 <= i < 8 and s.dr("kh", b0 + i, v=.74, H=("x.-.x.-.x.-.x...", "x.-.x.-.x.-.x.-x", "x.-xx.-.x.-xx.-.", "x.-xx.-.x.-xx.-x", "x.-xx.-.x.-xx.-.", "x.-xx.-xx.......")[i - 2], O="..............o." if i in (3, 5) else ".")
        i in (8, 9) and s.dr("kh", b0 + i, v=.7, P="....x.......x...")      # 悪魔のお茶: 足で閉じるハイハットだけ
        i < 8 and ch("wd", b0 + i, ("..............O.", "..........O.....", "..............O.", "..........O..o..", "......O.......O.", "..........O..o..", "......O.......O.", "..........O.....")[i], 80, 57, 74, 3, .82)
    ch("wd", b0 + 8, "O_______________", 66, 55, 71, 3, 1.0); ch("wd", b0 + 9, "O_______________", 62, 55, 71, 3, 1.0); glow("cho", b0 + 8, 58, 48, 66, 3); glow("cho", b0 + 9, 62, 48, 66, 3)
    PN(b0 + 2, "r:3 F#6:.5 r:.5", 74, st="be"); PN(b0 + 3, "r:3.25 F#5:.25 C#6:.5", 62, st="gp"); PN(b0 + 5, "r:3 D6:.25 B5:.25 F#5:.25 D5:.25", 70, st="gp"); PN(b0 + 7, "r:3 D5:.25 F#5:.25 C#6:.5", 82, st="mb"); CUP += [((b0 + 9) * 4 + 2.75, .9), ((b0 + 9) * 4 + 3.25, .55)]      # 棚の品: ベル・びん・新婚旅行（オルゴール）・お茶
    b = b0 + 10; s.dr("kt", b, v=.95, K="O.......O......."); rif(b, "B2:.4 r:3.6", 96); glow("cho", b, 66, 48, 66, 3); glow("cho", b0 + 11, 58, 46, 64, 3, pat="O_________......"); s.dr("kh", b0 + 11, v=.8, H="............x.xx")
# ============ 4. 売りたい（あまえて、ねだる。まるい音が、高い所で跳ねる。後半から4つ打ち） ============
if ON("売りたい"):
    b0 = AT["売りたい"]; OF = ("1 . 5 3+ . 5 1+ . . 5 3+ . 1+ . 5+ .", "1 . 5 . 3+ . 1+ 5 . 3+ . 5 1+ . . .", "1 . 5 3+ . 5 7 . . 5 3+ . 1++ . 5+ .", "1 . 5 . 1+ . 3+ 5 . 1+ . . 5+ . 3+ .")
    for i in range(8):
        b = b0 + i; glow("pd", b, 66 + 2 * i, 57, 76, 4); i < 7 and octv("sp", b, OF[i % 4], 76 + 2 * i, 59, 88); i >= 4 and i < 7 and ch("pc", b, "..o..o....o..o..", 78, 62, 79, 3, .8)
        bas(b, ("r-----------r-5-", "r---------r-----", "r-----------5-r-", "r-------r---r-i-", "r---..r-r---..r-", "r---..r-r---..r-", "r---..r-r---..r-", "r-----..........")[i], 94 + i, ("r---------------",) * 7 + ("r-----..........",) and (("r---------------",) * 7 + ("r-----..........",))[i])
        dr2(b, .86 + .02 * i, K=("O...............", "O.........o.....", "O...............", "O.......o...o...", "O...O...O...O...", "O...O...O...O...", "O...O...O...O...", "O.....O.........")[i], S=(None, None, None, None, "............O...", "....o.......O...", "............O...", "O.....O.........")[i], H=(None, None, "....x.......x...", "....x...x...x.x.", "x.-.x.-.x.-.x.-.", "x.-.x.-.x.-.x.-x", "........x.-.x...", None)[i], O=(None,) * 4 and ((None,) * 4 + ("..o...o...o...o.", "..o...o...o...o.", "..........o.....", None))[i])
        i < 4 and s.dr("kt", b, v=.8, SS="....x.......x...")
    pw(b0 + 4, "O_______________", 78); pw(b0 + 5, "O_______________", 82); pw(b0 + 6, "O_______O_______", 90); pw(b0 + 7, "O_____..........", 104); s.hit("kt", (b0 + 7) * 4, "C1", 104); fil3(b0 + 7, 1.0); gchop((b0 + 7) * 4 + 1.5, 4, "ss", -10, 0)
    PN(b0 + 1, "r:2.25 A4:.25 C#5:.25 E5:.25 A5:1", 60, st="gl"); PN(b0 + 3, "r:2.25 A5:.25 F#5:.25 D5:.25 A4:1", 64, st="gl")
# ============ 5. サビ（1＝売りたいわたし・2＝買いたい悪魔たち・3＝売らないわたし。旋律は同じ。伴奏は、3回ともちがう） ============
if ON("サビ1"):
    b0 = AT["サビ1"]
    BP = ("r.Rr.rR.r.Rr.rR.", "r.Rr.rR.r.R57.R.", "r.Rr.rR.r.Rr.rR.", "r.R.r.Rr.r.Rr.i.", "r.Rr.rR.r.Rr.rR.", "r-------....r.R.", "r.Rr.rR.r.Rr.rR.", "r.R.r.Rrr.Rrr.R.", "r.Rr.rR.r.Rr.r5R", "r.Rr.rR.r.R57.R.", "r.Rr.rR.r.Rr.rR.", "r.R.r.Rr.r5R7.i.", "r.Rr.rR.r.Rr.rR.", "r-------........", "r.Rr.rR.r.Rr.rR.", "r.Rr.rR.r.......")
    SP_ = ("O__O__O_____O___", "O_______..O_O_..", "O_____O___O_____", "O_____O_..O.O...", "O__O__O_____O_..", "O_______________", "O_____O___O_____", "O___O_O_O___O_..", "O__O__O_____O___", "O_______..O_O_..", "O_____O___O_____", "O_____O_..O.O...", "O___..O_____O_..", "O_______________", "O_..O_O___O_____", "")
    KP = ("O...O...O...O...", "O...O...O...O..o", "O...O...O...O...", "O...O...O...O.o.", "O...O...O...O...", "O...........O...", "O...O...O...O...", "O...O...O.......", "O...O...O...O...", "O...O...O...O..o", "O...O...O...O...", "O...O...O.o.O.O.", "O...O...O...O...", "O...............", "O...O...O...O...", "O...O...O.......")
    SNP = ("....o.......O...", "....o.......O...", "....o.......O..-", "....o..-....O...", "....o.......O...", "............O...", "....o.......O.-.", "....o...........", "....o.......O...", "....o.......O.-o", "....o.......O...", "....o..o....O...", "............O...", "O...............", "....o.......O...", "....o..........")
    for i in range(16):
        b = b0 + i; gold = i in (5, 13); bas(b, BP[i], 106, "..r-..r-..r-..r-" if not gold and i not in (7, 15) else "r-------........" if gold else "..r-..r-........", st="fb")
        ch("ss", b, SP_[i] if i != 15 else "O_____O_........", 88 + (0 if i < 8 else 5), 57, 76, 4, .96, avoid=av_(b)); pw(b, ("O..O..O.....O...", "............O.O.", "..............O.", "O.....O...O.O...", "O..O..O.....O...", "O_______........", "..............O.", "O...O.O.........", "O..O..O.....O...", "O_______....O.O.", "O___........O.O.", "O.....O...O.O...", "O.....O.....O...", "O_______........", "....O_O___..O.O.", "O..O..O.........")[i], 98 + (0 if i < 8 else 4))
        dr2(b, 1.0, K=KP[i], S=SNP[i].ljust(16, "."), O=None if gold else ("..o...o...o...o." if i not in (7, 15) else "..o...o........."), H=("x.-xx.-.x.-xx.-.", "x.-xx.-xx.-xx.-.", "x.-.x.-xx.-.x.-x", "x.-xx.-.x.-xx.-.")[i % 4] if not gold and i not in (7, 15) else None)
        i >= 8 and not gold and i != 15 and ch("pc", b, ("..o..o.o..o..o.o", "..o..o..o.o..o..")[i % 2], 82, 64, 81, 3, .8)
    s.hit("kt", b0 * 4, "C1", 114); s.hit("kt", (b0 + 8) * 4, "C2", 112); IM.append((b0 * 4, 35, -2)); IM.append(((b0 + 13) * 4, 36, -1)); fil3(b0 + 7); dr(b0 + 5, 1.0, "kt", T1="........o.......", T2=".........o......", T3="..........oo....")
    PN(b0 + 1, "r:2.5 F#4:.25 B4:.25 B5:.8 r:.2", 96, st="al"); PN(b0 + 3, "r:1.75 C#5:.25 B4:.25 A#4:.45 r:.05 F#4:.25 A#4:.25 C#5:.45 r:.3", 92, st="al"); PN(b0 + 9, "r:2.5 B4:.25 D5:.25 D6:.8 r:.2", 100, st="al"); PN(b0 + 11, "r:2 E5:.25 F#5:.25 A5:.45 r:.05 G5:.25 E5:.45 r:.3", 94, st="al")      # 歌のすき間で、1オクターブ跳ぶ音が返事をする
    for q_ in (5, 13): glow("cho", b0 + q_, 84, 55, 72, 4); PN(b0 + q_, "r:.5 B5:.5 E6:.5 G6:1.5", 74, st="be"); [s.add("dp", (b0 + q_) * 4, 3.8, m, 70) for m in (36, 43)]      # gold・sold: 悪魔の和音。太鼓が消えて、金色に光る
    b = b0 + 15; rif(b, "r:2.5 B2:.25 B2:.25 D3:.45 r:.05 C3:.45", 106); dr(b, 1.0, "kt", S="..........oo..O."); dr(b, 1.0, "st", S="..........oo..O.")
# ============ 6. かけ声1（くずれたリズム。木づち） ============
if ON("かけ声1"):
    b0 = AT["かけ声1"]; [rif(b0 + i, r_, 110) for i, r_ in ((0, RG_), (1, RH), (2, RG_), (3, RD), (4, RG_), (5, RH), (6, RG_))]; [PN(b0 + i, GB, 102, st="ab") for i in (0, 2, 4, 6)]; [gav((b0 + i) * 4 + 3.5) for i in (0, 2, 4, 6)]
    for i in range(7):
        dr2(b0 + i, 1.02, K=("....O.-.....O...", "O..O..O.O...O...", "....O.-...o.O...", "O..O......O.O...", "....O.-.....O...", "O..O..O.O...O...", "....O.-...o.O...")[i], S=("....O.......O...", "....O..-.-..O...", "....O.......O...", "....O...o.o.O...", "....O.......O...", "....O..-.o..O...", "....O.......O...")[i], H=("..x...x.x.x.....", "x.xx.-x.x.xx.-..", "..x...x.x.x.....", "x.xx.-x.x.xx....", "..x...x.x.x.....", "x.xx.-x.x.xx.-..", "..x...x.x.x.....")[i], O=None if i % 2 == 0 else "......o.........")
        i in (1, 3, 5) and ch("hs", b0 + i, "O__O__O_O___O_.." if i != 3 else "O_____O_O_......", 88, 59, 76, 3, .9); i in (4, 6) and ch("hs", b0 + i, "....O.......O...", 92, 59, 78, 3, .9)
    s.hit("kt", b0 * 4, "C1", 114); s.hit("kt", (b0 + 4) * 4, "C2", 112); gchop((b0 + 3) * 4 + 2.25, 4, "sS1k3", -2, 8); IM.append((b0 * 4, 35, -3))
    b = b0 + 7; rif(b, "F#2:.5 r:3.5", 112); dr2(b, 1.05, K="O...............", S="O..............."); s.hit("kt", b * 4, "C1", 110); scl(b, "gp", [None] * 6 + [14, 13, 12, 11, 10, 9, 8, 7, 6, 5], 78)
# ============ 7. はかり（左と右の皿: 左の音が上がると、右の音が下がる。針が回る。街灯が、ひとつずつ消えて、だれもいなくなる） ============
if ON("はかり"):
    b0 = AT["はかり"]; UP = list(range(0, 8)); DN_ = UP[::-1]
    scl(b0, "gp", [14, 13, 12, 11, 10, 9, 8, 7, None, 9, None, 11, None, 9, None, 7], 84); scl(b0 + 1, "sp", UP + DN_, 88, up=-0); scl(b0 + 1, "gp", [x + 7 for x in DN_ + UP], 84)
    for i, c in ((2, (7, 9, 12)), (3, (7, 10, 12))): scl(b0 + i, "gp", [c[j % 3] for j in range(16 if i == 2 else 10)], 84); i == 2 and scl(b0 + i, "sp", [c[j % 3] - 7 if j % 3 != 2 else None for j in range(16)], 78)
    scl(b0 + 3, "gp", [12, 10, 7, 10, 12, 10, 7, 10, 12], 82, step=1 / 6, beat=2.5, d=.15)      # 針が、速く回って、止まる
    for i in range(6): bas(b0 + i, ("r-..r.......r-5-", "r-..r.......7-5-", "r-..r.......r-5-", "r-..r.......r-i-", "r---------------", "r-----------i---")[i], 92, "r---------------" if i >= 4 else ""); s.dr("kt", b0 + i, v=.9, K=("O.........o.....", "O.........o.....", "O.....o...o.....", "O.....o...o.....", "O...............", "O.......o.......")[i], SS="....O.......O..." if i < 4 else "............x..."); i < 4 and s.dr("kh", b0 + i, v=.72, H=("..x...x...x...x.", "..x...x.x.x...xx", "..x...x...x...x.", "..x...x.x.x.....")[i])
    for i in (4, 5): glow("pd", b0 + i, 74, 59, 76, 4); birds(b0 + i, 62, 16, 76, 93, seed=3 + i)      # ろうそく
    b = b0 + 6; [s.add("wk", b * 4, L_, m, 74) for m, L_ in ((78, 1.5), (74, 2.5), (71, 3.5), (67, 4.5), (59, 6.0), (55, 7.0))]; [s.add("gl", b * 4 + q, .3, m, 74 - 5 * i) for i, (q, m) in enumerate(((1.5, 90), (2.5, 86), (3.5, 83), (4.5, 79), (6.0, 71), (7.0, 67)))]; s.dr("kt", b, v=.85, K="O..............."); bas(b, "r---------------", 88, "r---------------"); bas(b + 1, "r-----------....", 82, "r-----------....")      # 和音の中の音が、上から1つずつ消える
    CUP += [((b0 + 8) * 4 + 3.0, 1.0), ((b0 + 8) * 4 + 3.5, .5)]; [s.add("sub", (b0 + 8) * 4, 7.4, 35, 84), s.add("dp", (b0 + 8) * 4, 7.6, 47, 60)]; PN(b0 + 9, "r:1 B5:.5 C#6:.25 B5:.25 F#5:1", 70, st="mb")      # はかりの上で、たましいが、ふるえる
    s.add("sub", (b0 + 10) * 4, 2.0, 35, 84); s.add("sub", (b0 + 10) * 4 + 2, 1.9, 36, 84); glow("cho", b0 + 10, 66, 48, 66, 3); glow("cho", b0 + 11, 60, 46, 64, 3, pat="O_________......"); s.add("sub", (b0 + 11) * 4, 2.4, 30, 86); rif(b0 + 11, "r:3 A2:.25 A#2:.25 r:.5", 100); dr(b0 + 11, .95, "kt", K="............O.O.", S="............o.oO"); dr(b0 + 11, .95, "st", S="............o.oO")
# ============ 8. せり（値段が上がるたびに、半音ずつ上がる。太鼓は、1つずつ増える） ============
if ON("せり"):
    b0 = AT["せり"]
    for i in range(12):
        b = b0 + i; g3 = i // 4; last = i == 11; bas(b, ("r..r..r.r..r..r.", "r..r..r.r..5..r.", "r..r..r.r..r..r.", "r..r..r.r.......", "r..rr.r.r..rr.r.", "r..rr.r.r..5r.r.", "r..rr.r.r..rr.r.", "r..rr.r.r.......", "r.rrr.rrr.rrr.rr", "r.rrr.rrr.rrr.rr", "r.rrr.rrr.rrr.rr", "r-----..........")[i], 96 + i, ("r-------r-------" if not last else "r-----.........."))
        dr2(b, .9 + .012 * i, K="O...O...O...O..." if not last else "O.....O.........", S=("............o...", "............o...", "............o...", "............O.oo", "....o.......O...", "....o.......O...", "....o.......O..-", "....o.......O.oo", "....O.......O...", "....O...O...O...", "..o.o.o.o.o.O.O.", "O.....O.........")[i], H=(None, None, "....x.......x...", "....x...x...x...", "x...x...x...x...", "x...x...x...x...", "x.-.x.-.x.-.x.-.", "x.-.x.-.x.-.x.-.", "x.-xx.-xx.-xx.-x", "x.-xx.-xx.-xx.-x", "x.-xx.-xx.-xx.-x", None)[i], O="..o...o...o...o." if i >= 8 and not last else None)
        i < 11 and i % 2 == 1 and dr(b, .8, "kt", T4="..........o.....", T3=".............o..")
        pw(b, ("................", "........O..O..O.", "................", "..........O.....", "........O.......", "..........O..O..", "................", "..........O.....", "O.............O.", "O.............O.", "O...............", "O_____..........")[i], 94 + 1.5 * i); i in (3, 7) and rif(b, "r:3 %s:.45 r:.55" % ("B2", "", "C3")[(i - 3) // 2], 110)      # 前の調の主音が、次の調への入り口になる
        glow("ss", b, 46 + 3 * i, 52, 70, 4) if not last else ch("ss", b, "O_____..........", 96, 57, 78, 4, .96)
    [s.hit("kt", (b0 + q_) * 4, c_, v_) for q_, c_, v_ in ((4, "C1", 100), (8, "C2", 108), (11, "C1", 112))]; [IM.append(((b0 + q_) * 4, r_, g_)) for q_, r_, g_ in ((4, 36, -6), (8, 37, -4))]; fil3(b0 + 11, 1.05); gchop((b0 + 11) * 4 + 3.67, 6, "S5", 0, 6)
# ============ 9. サビ2（悪魔たち。前の半分は、半分の速さで、重く。うしろの半分は4つ打ち） ============
if ON("サビ2"):
    b0 = AT["サビ2"]
    for i in range(16):
        b = b0 + i; gold = i in (5, 13); hv = i < 8
        bas(b, ("r-----r---r-5-7-", "r-------..r-R---", "r-----r---r-5-r-", "r---r---......i-", "r-----r---r-5-7-", "r-------........", "r-----r---r-5-r-", "r-----r-r---r---", "r.Rr.rR.r.Rr.rR.", "r.Rr.rR.r.R57.R.", "r.Rr.rR.r.Rr.rR.", "r.R.r.Rr.r5R7.i.", "r.Rr.rR.r.Rr.rR.", "r-------........", "r.Rr.rR.r.Rr.rR.", "r-------........")[i], 108, ("r-----r---------" if hv and not gold else "r-------........" if gold or i == 15 else "..r-..r-..r-..r-"), st="hb" if hv else "fb")
        ch("hs", b, ("O_____O___O_____", "O_______..O_O_..", "O_____O___O_____", "O___O___........", "O_____O___O_____", "O_______________", "O_____O___O_____", "O_____O_O___O___", "O__O__O_____O___", "O_______..O_O_..", "O_____O___O_____", "O_____O_..O.O...", "O__O__O_____O___", "O_______________", "O_____O___O_____", "O_______........")[i], 92, 57, 77, 4, .95, avoid=av_(b))
        pw(b, ("O_____O___O_____", "O_______....O.O.", "O_____O___O_____", "O___O___........", "O_____O___O_____", "O_______........", "O_____O___O_____", "O___O_O_O___O___", "O..O..O.....O...", "O_______....O.O.", "O___..O___..O.O.", "O.....O...O.O...", "O..O..O.....O...", "O_______........", "O___..O___..O.O.", "O_______........")[i], 104, lo=38)
        if hv: dr2(b, 1.04, "ki", K=("O.....O...o.....", "O..O......O..O..", "O.....O...o.....", "O..O............", "O.....O...o.....", "O...............", "O.....O...o.....", "O..O......O.O...")[i], S=("........O.......", "........O.......", "........O......-", "........O.......", "........O.......", "........O.......", "........O......-", "........O.....oo")[i] if not gold else None, H=("x...x...x...x...", "x...x...x.x.xxxx", "x...x...x...x...", "x...x...x.......", "x...x...x...x...", None, "x...x...x...x.x.", "x...x...x...x...")[i]); dr(b, .9, "kt", K=("O.....O...o.....", "O..O......O..O..", "O.....O...o.....", "O..O............", "O.....O...o.....", "O...............", "O.....O...o.....", "O..O......O.O...")[i])
        elif gold: dr2(b, 1.05, "ki", K="O...............", S="O...............")
        elif i == 15: dr2(b, 1.05, "ki", K="O...O...........", S="....O...........", O="..o.............")
        else: dr2(b, 1.02, K=("O...O...O...O...", "O...O...O...O..o", "O...O...O...O...", "O...O...O.o.O.O.")[i % 4], S=("....o.......O...", "....o.......O.-o", "....o.......O...", "....o..o....O.O.")[i % 4], O="..o...o...o...o.", H="x.-xx.-xx.-xx.-x"); dr(b, .8, "ki", S="....O.......O...")
    [s.add("wb", (b0 + q_) * 4 + a_, d_, m_, 104) for q_, a_, d_, m_ in ((1, 2.5, 1.2, 34), (3, 2.0, 1.7, 33), (9, 2.5, 1.2, 34), (11, 2.0, 1.2, 36))]      # 歌のすき間で、うなる
    [s.hit("ki", (b0 + q_) * 4, "C1", 116) for q_ in (0, 8)]; [IM.append(((b0 + q_) * 4, r_, g_)) for q_, r_, g_ in ((0, 38, 0), (5, 39, -2), (8, 38, -3), (13, 39, 0))]; fil3(b0 + 7, 1.05, "ki"); dr(b0 + 3, 1.0, "ki", T3="............O...", T4="..............O.")
    for q_ in (5, 13): glow("cho", b0 + q_, 90, 53, 70, 4); PN(b0 + q_, "r:.5 D6:.5 G6:.5 Bb6:1.5", 70, st="be")
# ============ 10. ささやき → たましい（みんな消えて、心臓と、ピアノと、オルゴール） ============
if ON("ささやき"):
    b0 = AT["ささやき"]; [s.add("ht", (b0 + i) * 4 + 0, .8, 60, 100 - 6 * i) for i in range(4)]; [s.add("ht", (b0 + i) * 4 + 2, .8, 60, 88 - 6 * i) for i in range(3)]; [ch("dp", b0 + i, "O_______________", 66, 48, 64, 3, 1.0, avoid=avr_(b0 + i)) for i in range(4)]; [glow("cho", b0 + i, 56, 53, 69, 4) for i in (2, 3)]
    [ped(b0 + i) for i in range(4)]; PN(b0, "D3,A3:2 r:.5 E4:.5 A4:1", 58, st="fp"); PN(b0 + 1, "F3,C4:2 r:.25 G4:.25 C5:.5 A4:1", 60, st="fp"); PN(b0 + 2, "G3,D4:2 F4:.5 A4:1.5", 58, st="fp"); PN(b0 + 3, "Bb2,F3:1.5 D4:.5 F4:.5 A4:.5 C5:1", 62, st="fp")
if ON("たましい"):
    b0 = AT["たましい"]; [ped(b0 + i) for i in range(10)]; [s.add("sub", (b0 + i) * 4, 3.8, m_, 68) for i, m_ in enumerate((34, 33, 31, 38, 34, 36, 33, 31, 34, 34))]
    for i, (a_, v_) in enumerate((("Bb2,F3:1.5 D4:.5 A3:.5 D4:.5 F4:1", 60), ("A2,F3:1.5 C4:.5 F4:.5 C4:.5 A3:1", 60), ("G2,D3:1.5 Bb3:.5 F4:.5 D4:.5 Bb3:1", 62), ("D3,A3:1.5 F4:.5 C4:.5 A3:.5 F4:1", 60), ("Bb2,F3:1 D4:.5 A4:1 F4:.5 D4:1", 64), ("C3,G3:1 E4:.5 G4:.5 C4:.5 E4:.5 G4:1", 68), ("A2,F3:1 C4:.5 F4:1 A4:.5 C4:1", 72), ("G2,D3:1 Bb3:.5 D4:.5 F4:.5 D4:.5 Bb3:1", 68), ("Bb2,F3,D4:3.5 r:.5", 58), ("Bb2,F3:2.5 r:1.5", 46))): PN(b0 + i, a_, v_, st="fp")
    [glow("pd", b0 + i, 52 + 3 * i, 57, 74, 4) for i in range(1, 8)]
    PN(b0 + 1, "r:2.5 A5:.5 r:1", 66, st="mb"); PN(b0 + 3, "r:3 F5:.75 E5:.25", 78, st="mb"); PN(b0 + 4, "D5:.5 D6:1.5 r:2", 84, st="mb"); PN(b0 + 5, "r:3 C6:.5 Bb5:.25 A5:.25", 78, st="mb"); PN(b0 + 6, "Bb5:.5 A5:1.5 r:2", 78, st="mb"); PN(b0 + 7, "r:3.5 A5:.25 C6:.25", 70, st="mb"); PN(b0 + 8, "D6:1 r:3", 72, st="mb")      # 「いつもの歌」
    PN(b0 + 9, "r:3 F5:.75 E5:.2", 84, st="mb")      # ★「Take my ……」まで鳴って、「soul」の音が来ない。その音（レ）を、声が「No.」で歌う
if ON("いや"):
    b0 = AT["いや"]; gchop((b0 + 1) * 4 + 2, 4, "S1k2!S34k", 0, 10); dr(b0 + 1, 1.0, "nk", K="........O......."); rif(b0 + 1, "r:3.5 C3:.25 C#3:.2", 108)
# ============ 11. サビ3（売らない。生の太鼓とピアノが、はじめて入る。悪魔の和音は、もう出ない） ============
if ON("サビ3"):
    b0 = AT["サビ3"]; HP = ("O..O..O...O..O..", "O..O..O.O..O....", "O..O..O...O..O.O", "O..O..O.O..O..O.")
    for i in range(16):
        b = b0 + i; gold = i in (5, 13); end = i == 15
        bas(b, ("r.Rr.rR.r.Rr.rR.", "r.Rr.rR.r.R57.i.", "r.Rr.rR.r.Rr.r5.", "r.R.r.Rr.r.R.ri.", "r.Rr.rR.r.Rr.r7.", "r-..r.R.r-5-7-R-", "r.Rr.rR.r.Rr.rR.", "r.R.r.R.r.R.r.i.", "r.Rr.rR.r.Rr.r5R", "r.Rr.rR.r.R57.R.", "r.Rr.rR.r.Rr.rR.", "r.R.r.Rr.r5R7.i.", "r.Rr.rR.r.Rr.rR.", "r-..r.R.r-5-7-R-", "r.R.r.Rrr.R.r.i.", "r---------......")[i], 108, "..r-..r-..r-..r-" if not end else "r---------......", st="fb")
        ch("ss", b, ("O__O__O_____O___", "O_______..O_O_..", "O_____O___O_____", "O_____O_..O.O...", "O__O__O_____O___", "O_____O___O_____", "O_____O___O_____", "O___O_O_O___O_O_")[i % 8] if not end else "O_________......", 92, 58, 78, 4, .96, avoid=av_(b))
        pw(b, ("O..O..O.....O...", "O_______....O.O.", "O___..O___..O.O.", "O.....O...O.O...", "O..O..O.....O...", "O_____O_____O_O_", "O___..O___..O.O.", "O...O.O.O...O.O.")[i % 8] if not end else "O_________......", 102, lo=41)
        ch("pn", b, HP[i % 4] if not end else "O_________......", 92 + (0 if i < 8 else 5), 60, 81, 4, .82); [s.add("pn", b * 4 + q_, .4, k.rt(k.at(b * 4 + q_), 34), 90) for q_ in ((0, 1.5, 2.5) if not end else (0,))]
        K_ = ("O...O...O...O...", "O...O...O...O..o", "O...O...O...O...", "O...O...O.......", "O...O...O...O...", "O...O...O...O.O.", "O...O...O...O...", "O...O...........")[i % 8]; S_ = ("....O.......O...", "....O.......O..-", "....O..-....O...", "....O...........", "....O.......O...", "....O.......O.-o", "....O..-.-..O...", "....O...........")[i % 8]
        if end: K_, S_ = "O.........O.....", "..........O....."
        dr(b, 1.0, "kt", K=K_); dr(b, 1.02, "nk", K=K_, S=S_); dr(b, .9, "st", S=S_)
        not end and dr(b, .95, "nk", **({"O": "..o...o...o...o.", "H": "x...x...x...x..."} if i < 8 else {"RB": "..o...o...o...o.", "RD": "x...x...x...x..."})); i >= 8 and not end and dr(b, .8, "kh", O="..o...o...o...o.")
    for q_, t_, a_, z_ in ((3, "S1kS2k3k", 0, 8), (7, "!Sss1k2!S3k4k5", 2, 10), (11, "S1k!S2k34", 2, 10)): gchop((b0 + q_) * 4 + (2.5 if q_ == 7 and False else 4 - len(GP.parse(t_)) / 4), 4, t_, a_, z_)
    [s.hit("nk", (b0 + q_) * 4, c_, 118) for q_, c_ in ((0, "C1"), (4, "C2"), (8, "C1"), (12, "C2"), (15, "C1"))]; IM.append((b0 * 4, 34, 0)); IM.append(((b0 + 15) * 4, 38, -2))
    PN(b0 + 1, "r:2.5 F4:.25 A4:.25 F5:.8 r:.2", 96, st="al"); PN(b0 + 3, "r:2 E5:.25 D5:.25 C5:.45 r:1.05", 92, st="al"); PN(b0 + 9, "r:2.5 A4:.25 D5:.25 D6:.8 r:.2", 100, st="al"); PN(b0 + 5, "r:2 F5:.25 G5:.25 A5:.45 r:.05 D5:.25 D6:.45 r:.3", 94, st="al"); PN(b0 + 13, "r:2 A5:.25 G5:.25 F5:.45 r:.05 D5:.25 A5:.45 r:.3", 96, st="al")
    for i in range(8, 15): octv("gp", b0 + i, (". . 5 . 3+ . . 1+ . . 5 . 3+ . 1++ .", ". 1+ . 5 . . 3+ . . 1++ . 5+ . 3+ . .")[i % 2], 78, 67, 93)
    b = b0 + 15; gchop(b * 4 + 2.0, 4, "S1k!S3", 0, 8)
# ============ 12. かけ声2（ニ調。「twice」は、きれいな5度。さいごの木づちは、鳴らない） ============
if ON("かけ声2"):
    b0 = AT["かけ声2"]; XA = "r:1 C3:.42 r:1.58 D3:.46 r:.54"; XH = "Bb2:.6 r:.15 Bb2:.6 r:.15 C3:.42 r:.08 D3:.9 r:.1 D3:.5 r:.5"; XB = "r:.5 A1:.2 r:.05 B1:.2 r:.05 C2:.45 r:1.05 B1:.2 r:.05 C2:.2 r:.05 D2:.46 r:.54"; XD = "Bb2:.75 Bb2:.25 r:.5 C3:.5 D3:.5 r:.25 F3:.25 G3:.25 A3:.25 D3':.3 r:.2"
    [rif(b0 + i, r_, 112) for i, r_ in ((0, XA), (1, XH), (2, XA), (3, XD), (4, XA), (5, XH))]; [PN(b0 + i, XB, 104, st="ab") for i in (0, 2, 4)]; [gav((b0 + i) * 4 + 3.5) for i in (0, 2, 4)]
    for i in range(6):
        K_ = ("....O.......O...", "O..O..O.O...O...", "....O.....o.O...", "O..O......O.O...", "....O.......O...", "O..O..O.O...O...")[i]; S_ = ("....O.......O...", "....O..-.-..O...", "....O.......O...", "....O...o.o.O...", "....O.......O...", "....O..-.o..O...")[i]; dr(b0 + i, 1.0, "kt", K=K_); dr(b0 + i, 1.02, "nk", K=K_, S=S_, O="......o........." if i % 2 else ".", H=("..x...x.x.x.....", "x.xx.-..x.xx.-..")[i % 2]); dr(b0 + i, .92, "st", S=S_)
        i in (1, 3, 5) and ch("ss", b0 + i, "O__O__O_O___O_.." if i != 3 else "O_____O_O_......", 90, 59, 78, 4, .9); i in (0, 2, 4) and ch("pn", b0 + i, "....O.......O...", 98, 60, 81, 4, .8)
    [s.hit("nk", (b0 + q_) * 4, c_, 116) for q_, c_ in ((0, "C1"), (4, "C2"))]; gchop((b0 + 3) * 4 + 2.25, 4, "sS1k3", -2, 8)
    b = b0 + 6; rif(b, "r:1 C3:.42 r:1.58 D3:.9 r:.1", 112); PN(b, "r:.5 A1:.2 r:.05 B1:.2 r:.05 C2:.45 r:1.55 D2:.9 r:.1", 102, st="ab"); dr(b, 1.0, "kt", K="....O.......O..."); dr(b, 1.02, "nk", K="....O.......O...", S="....O.......O..."); dr(b, .92, "st", S="....O.......O..."); ch("pn", b, "....O.......O___", 98, 60, 81, 4, .9)
    BL.append(((b0 + 7) * 4 + 1.5, 1.0))      # ★ 木づちを待っている所で、店のドアのベルが鳴る
# ============ 13. 外（空が青い。声とオルゴールが、はじめて、いっしょに歌う） ============
if ON("外"):
    b0 = AT["外"]; [ped(b0 + i) for i in range(10)]
    for i in range(10): glow("wk", b0 + i, 58 if i < 4 else 64, 57, 74, 4); s.add("sub", (b0 + i) * 4, 3.8, (38, 35, 31, 33, 38, 40, 31, 33, 38, 38)[i], 70)
    for i, r_ in enumerate((15, 16, 9, 21, 12, 14, 9, 21)): S1("fp", b0 + i, r_, "L", .74, -4, KD)
    for i in (2, 3, 4, 5): octv("sp", b0 + i, ("1 . . 5 . . 3+ . . . 1+ . . 5 . .", ". . 3+ . . 5 . . 1+ . . . 5+ . . .")[i % 2], 66, 62, 86)
    PN(b0 + 3, "r:3 A5:.5 D6:.5", 62, st="gl"); PN(b0 + 5, "r:2.5 B5:.5 E6:1", 60, st="gl")
    PN(b0 + 6, "F#5:.75 E5:.25 D5:.5 D6:1.5 C#6:.5 B5:.25 A5:.25", 66, st="mb"); PN(b0 + 7, "B5:.5 A5:2 r:1.5", 62, st="mb"); PN(b0 + 8, "F#5:.75 E5:.25 D5:.5 D6:1.5 C#6:.5 B5:.25 A5:.25", 88, st="mb")      # 「たましいが、うたっていた」で先にオルゴール →「わたしも」のあと、いっしょに; PN(b0 + 9, "B5:.5 A5:3", 82, st="mb"); PN(b0 + 8, "D3,A3,F#4:4", 56, st="fp"); PN(b0 + 9, "G2,D3,B3:1.5 D3,A3,F#4:2.5", 52, st="fp")
# 伴奏>>
# ============ 効果音（ぜんぶ計算で作る。拍と調に合わせて置く） ============
def boom(root, sec=1.8):      # 低い一撃。高い所から、根音（28〜40）まで、すっと落ちて、のびる
    t = np.arange(int(sec * SR)) / SR; f0 = 440 * 2 ** ((root - 69) / 12); f = f0 * (1 + 3.0 * np.exp(-t / .036) + .5 * np.exp(-t / .16)); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-np.maximum(t - .1, 0) / .5) * np.minimum(1, t / .002); y = np.tanh(y * 2.2) * .9; y[-4000:] *= np.linspace(1, 0, 4000); return y.astype(np.float32)
def custom(only=()):
    import sfx; N = int(s.dur * SR); W = lambda n: not only or n in only; sv = lambda n, o: sf.write(s.path(n), (o * (.9 / max(1e-6, float(np.abs(o).max())))).astype(np.float32), SR, subtype="PCM_24"); R = np.random.default_rng(1813); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    def put(o, t, y, L=1.0, R_=1.0):
        i = int(t * SR); j = max(0, -i); n = min(len(y) - j, N - max(0, i))
        if n > 0: y = y[j:j + n]; o[max(0, i):max(0, i) + n] += (np.stack([y * L, y * R_], 1) if y.ndim < 2 else y * np.array([[L, R_]]))
    def rings(P, sec, at=.0006): t = np.arange(int(sec * SR)) / SR; y = sum(a * np.sin(2 * np.pi * f * t + i) * np.exp(-t / d) for i, (f, a, d) in enumerate(P)); return (y * np.minimum(1, t / at) * np.clip((sec - t) / .03, 0, 1)).astype(np.float32)
    def nz(sec, tau, *e): n = int(sec * SR); return eq((R.standard_normal(n) * np.exp(-np.arange(n) / SR / tau)).astype(np.float32)[:, None].repeat(2, 1), *e)[:, 0]
    if W("im") and IM:
        o = np.zeros((N, 2), np.float32)
        for q, r_, g_ in IM: x = sfx.make("impact", 3.6, BPM, 3, r_) * .45; y = boom(r_, 1.8); x[:len(y)] += y[:len(x), None] * .8; put(o, s.sec(q), x * 10 ** (g_ / 20))
        sv("im", o)
    if W("gv") and GV:      # 木づち（せりの「カン！」）: かたい木の板をたたく。胴の低い音＋木の「カンッ」＋小さくはね返る2打め。高さは シ・ファ♯（ニ調の所では レ・ラ）
        o = np.zeros((N, 2), np.float32)
        for q, v in GV:
            up = 3 if ON("かけ声2") and q >= AT["かけ声2"] * 4 else 0; f = lambda m: hz(m + up); y = rings([(f(54), 1.0, .055), (f(66), .75, .045), (f(78) * 1.01, .62, .032), (f(85) * .995, .50, .022), (f(90) * 1.02, .30, .012), (f(97), .16, .007)], .5); c = nz(.5, .0035, hpf(1400), lpf(9000)) * .55; y = y + c; z = np.zeros(len(y) + int(.12 * SR), np.float32); z[:len(y)] += y; k_ = int(.083 * SR); z[k_:k_ + len(y)] += y * .17; put(o, s.sec(q), np.tanh(z * 1.5) * .8 * v, 1.0, .94)
        sv("gv", o)
    if W("bl") and BL:      # 店のドアのベル: ばねの先の小さなベルが、何度かゆれて鳴る（ファ♯。ロ短調でもニ長調でも、和音の中の音）
        o = np.zeros((N, 2), np.float32)
        for q, v in BL:
            for i, (dt, a) in enumerate(((0, 1.0), (.088, .62), (.205, .80), (.318, .46), (.52, .55), (.76, .30), (1.08, .20), (1.47, .11))): b_ = hz(90) * (1 + R.normal(0, .0012)); y = rings([(b_, 1.0, .85), (b_ * 2.003, .34, .50), (b_ * 2.74, .40, .36), (b_ * 3.76, .20, .20), (b_ * 5.35, .12, .10)], 2.6, .0012) * a * v; p_ = .12 * (-1) ** i; put(o, s.sec(q) + dt, y * .5, 1 - p_, 1 + p_)
        sv("bl", o)
    if W("cup") and CUP:      # お茶のカップを、皿に置く「チン」
        o = np.zeros((N, 2), np.float32)
        for q, v in CUP: y = rings([(hz(95), 1.0, .11), (hz(95) * 1.72, .55, .07), (hz(95) * 2.61, .32, .04), (hz(95) * 3.9, .14, .02)], .5, .0008); put(o, s.sec(q), y * .6 * v, .62, 1.0)
        sv("cup", o)
    if W("lat") and LAT:      # ドアの「カチャ」
        o = np.zeros((N, 2), np.float32)
        for q in LAT:
            for dt, a, f_ in ((0, .7, 1900), (.085, 1.0, 1300)): y = rings([(f_, .6, .009), (f_ * 1.63, .35, .006), (240, .6, .014)], .16) + nz(.16, .004, hpf(900), lpf(7000)) * .5; put(o, s.sec(q) + dt, y * a, 1.0, .8)
        sv("lat", o)
    if W("muf") and ON("扉") and os.path.exists(s.path("rfm")):      # 床ごしにもれてくる、下の店の音楽。1小節（＝階段ひとつ）ごとに、はっきりする
        a, z_ = int(s.sec(AT["扉"] * 4) * SR), int(s.sec((AT["扉"] + 4) * 4) * SR); g_ = lambda n, v: (lambda x: x / (np.sqrt((x[np.abs(x).max(1) > 1e-3] ** 2).mean()) + 1e-9) * v)(s.load(n)[a:z_]); x = g_("rfm", .11) + g_("abm", .10) + g_("ktm", .12); y = np.zeros_like(x); b_ = (z_ - a) / 4; u = np.arange(len(x)) / b_
        for i, (f_, g0) in enumerate(((150, -1), (250, -1), (460, 0), (1000, 0))): w = np.clip((u - i) / .03 + .5, 0, 1) * np.clip((i + 1 - u) / .03 + .5, 0, 1) if i not in (0, 3) else np.clip((1 - u) / .03 + .5, 0, 1) if i == 0 else np.clip((u - 3) / .03 + .5, 0, 1); e_ = eq(x, lpf(f_), lpf(f_ * 1.2), pk(95, 2, 1)); e_ = e_ * (.085 / np.sqrt((e_ ** 2).mean())) * 10 ** (g0 / 20); y += e_ * w[:, None].astype(np.float32)
        o = np.zeros((N, 2), np.float32); o[a:z_] = W_.width(y, .5); sv("muf", o)
import synth as W_
# ============ 調声（1音ずつの音程の線。tuning.py） ============
import tuning as TN
def line_at(b): return next(((n, j, m_) for a, z_, n, j, m_ in LINE if a - .01 <= b < z_ - .01), ("", -1, True))
def how(N, b, i):
    n, q = k.where(b); L = N[i][1]; h = ("下", "なし", "下", "上", "なし", "下", "なし")[i * 5 % 7]
    if n == "店": return dict(dip=.85, head=h, late=.2, vib=.2, tail="抜", talk=.3)      # 低く、話すように
    if n == "はかり": return dict(dip=.85, head=h, late=.2, vib=.25, tail="抜", talk=.2)
    if n == "売りたい": return dict(dip=.8, head="下", late=.4, vib=.45, tail="抜", talk=.15)      # すなおに、ねだる
    if n in ("前奏", "かけ声1", "かけ声2"): return dict(dip=.85, head="下", late=.3, vib=.3, tail="抜", talk=.15)      # 売り子
    if n == "せり": return dict(dip=.9, head="上" if i % 3 == 0 else "下", late=.2, vib=.3, tail="抜", talk=.15)
    if n == "ささやき": return dict(dip=.5, head="なし", late=.5, vib=.35, tail="抜", talk=.1, leap=.7)
    if n in ("たましい", "外"): return dict(dip=.55, head="下" if i % 2 else "なし", late=.6, vib=.5, tail="抜", talk=.1, leap=.8)
    if n == "いや": return dict(dip=.3, head="なし", late=0, vib=0, tail="抜", talk=.1)
    return dict(dip=.9, head=h, late=.3, vib=.6, tail="抜", leap=1.1, talk=.12)      # サビ
def tune(x):
    b = x["bar"] * 4 + x["pos"]; n, q = k.where(b); L = x["len"]
    if KIND[n] in ("chorus", "drop"): return ("!" if L >= 1 or x["head"] else "") + ("~" if L >= 1.5 else "")
    return ("?" if L <= .5 and not x["head"] and q % 1 > .01 else "") + ("~" if L >= 1.5 else "")
def DR(N, sd, am=1.0):
    N = sorted(N); D = TN.draw(N, s.sec, lambda b, i: how(N, b, i), sd, am, {})
    for q, d_ in D:      # 行ごとの、線の深さ
        f = next((f for a, z_, f in DRM if a - .01 <= q < z_ - .01), 1.0)
        if f != 1: d_["p"] = [[[x, y, round(v * f, 3)] for x, y, v in ln] for ln in d_["p"]]
    return D
VX = k.vox(); PCS = lambda b, d=0: pcs(k.at(b if d < 1.2 or (b // 4 + 1) * 4 - b > .6 else (b // 4 + 1) * 4 + .01)); VO = "clear"
SOFT = dict(enLevel=-14.0)      # 重ねる声は、子音をほとんど鳴らさない（言葉が にじまないように）
EN = dict(voice="teto-en", blend=None, formant=1.03, enMap=EMAP, deess=20.0, air=0.0, eq=[["peak", 5200, 0.9, -4.5], ["hshelf", 8500, 0.7, -5.0]], sCons=0.0, debreath=0.0, declick=0.0, declick2=1.0, enLevel=2.0)
IN = lambda n, a=0, z_=99: [e for e in NOTES if k.where(e[0])[0] == n and a * 4 - .05 <= k.where(e[0])[1] < z_ * 4 - .05]
# せりの客: 言葉ごとに、ちがう声（口の形）で、左・右・うしろから
BD = {"b1": IN("せり", 0, 0.58) + IN("せり", 8, 9) + IN("せり", 10.6, 12), "b2": IN("せり", 2, 4) + IN("せり", 9, 10), "b3": IN("せり", 4, 8) + IN("せり", 10, 10.6)}
def heal(N):      # ハモリで、頭の音がぬけて「ー」だけ残った所は、もとの音節で歌いなおす
    o = []
    for e in sorted(N):
        if e[3] == "ー" and not (o and abs(o[-1][0] + o[-1][1] - e[0]) < 1e-3): e = (*e[:3], next(x[3] for x in reversed(sorted(NOTES)) if x[0] < e[0] and x[3] != "ー"))
        o.append(e)
    return o
OUT = {id(e) for n in BD for e in BD[n]}; MAIN = [e for e in NOTES if id(e) not in OUT or k.where(e[0])[1] >= 42.4 and k.where(e[0])[0] == "せり"]      # さいごの「the shore」は、わたしも
VX.N["voc"] = MAIN; VX.N["dv"] = DN; [VX.N.__setitem__(n, BD[n]) for n in BD]
CHO_ = [e for n in ("サビ1", "サビ2", "サビ3") for e in IN(n)]; GO_ = [e for n in ("前奏", "かけ声1", "かけ声2") for e in IN(n)]; D2 = [e for e in IN("サビ2") if e[1] >= 1 or any(abs(x[0] + 0 - e[0] - e[1]) < 1e-3 and x[3] == "ー" and x[1] >= 1 for x in NOTES)]
VX.N["dbl1"] = CHO_ + IN("売りたい", 4, 8); VX.N["dbl2"] = VX.N["dbl1"]; VX.N["g1"] = GO_; VX.N["g2"] = GO_; VX.N["g3"] = [(a, b_, p - 12, w) for a, b_, p, w in GO_]
VX.N["low"] = [(a, b_, p - 12, w) for a, b_, p, w in IN("店", 0, 10)]      # 店: 1オクターブ下の声
VX.N["m1"] = [(a, b_, p - 12, w) for a, b_, p, w in D2]; U_ = lambda N, n, a, z_, **o: VX.under(N, PCS, (AT[n] + a) * 4 - .1, (AT[n] + z_) * 4 - .1, **o) if ON(n) else []
VX.N["m2"] = U_(D2, "サビ2", 0, 16); VX.N["m3"] = U_(D2, "サビ2", 0, 16, up=True, lo=60)      # 悪魔の合唱: 下・3度下・3度上
VX.N["voc2"] = sorted(U_(NOTES, "サビ1", 8, 16) + U_(NOTES, "サビ3", 0, 16) + U_(NOTES, "ささやき", 2, 4) + U_(NOTES, "売りたい", 6, 8)); VX.N["voc3"] = [(a, b_, 78 if p == 79 and k.where(a)[1] >= 58 else p, w) for a, b_, p, w in U_(NOTES, "サビ3", 8, 16, up=True, lo=60)]
HU_ = (lambda b: [(b, .75, 66, "_u"), (b + .75, .25, 64, "ー"), (b + 1, .5, 62, "ー"), (b + 1.5, 1.5, 74, "ー"), (b + 3, .5, 73, "ー"), (b + 3.5, .25, 71, "ー"), (b + 3.75, .25, 69, "ー"), (b + 4, .5, 71, "ー"), (b + 4.5, 2.9, 69, "ー")])((AT["外"] + 8) * 4) if ON("外") else []; VX.N["hum"] = HU_      # さいごの鼻歌
for n_ in VX.N: VX.N[n_] = heal(VX.N[n_])
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({n: v for n, v in {"前奏": (.1, .1), "店": (-.3, -.15), "売りたい": (-.15, .2), "サビ1": (.25, .4), "かけ声1": (.15, .2), "はかり": (-.2, 0), "せり": (.1, .4), "サビ2": (.35, .45), "ささやき": (-.45, -.45), "たましい": (-.4, -.15), "いや": (0, 0), "サビ3": (.4, .6), "かけ声2": (.3, .35), "外": (-.3, -.35)}.items() if ON(n)})
    VB = {"drop": 7, "verse": 6, "pre": 9, "chorus": 13, "bridge": 9, "intro": 6}; nov = lambda x: ""
    def V(n, N, tn, vb, dy, hm, sd, am, **o):
        if W(n) and N: VX.sing(n, sorted(N), VO, tn, vb, dy, **(dict(human=hm) if n != "voc" else {}), more=(dict(human=hm) if n == "voc" else {}) | dict(draw=DR(N, sd, am)) | EN | o)
    V("voc", MAIN, tune, VB, DY, .18, 1, 1.0); V("dv", DN, nov, {"verse": 5}, [], .2, 5, .9, formant=.82, enMap=None)      # 悪魔: 口の形を大きく（低く聞こえる）
    for n, f_ in (("b1", .97), ("b2", 1.09), ("b3", 1.03)): V(n, BD[n], tune, {"pre": 7}, DY, .2, 6, .9, formant=f_)
    for n, f_, sd in (("dbl1", 1.03, 2), ("dbl2", 1.08, 3)): V(n, VX.N[n], tune, {"chorus": 10, "pre": 8}, [], .4, sd, .8, formant=f_, enMap=None, **SOFT)
    for n, f_, sd in (("g1", .92, 7), ("g2", 1.14, 8), ("g3", .84, 9)): V(n, VX.N[n], nov, {"drop": 5}, [], .45, sd, .8, formant=f_, enMap=None, **SOFT)
    V("low", VX.N["low"], nov, {"verse": 4}, [], .3, 10, .7, formant=.9, enMap=None, enLevel=-9.0)
    for n, f_, sd in (("m1", .80, 11), ("m2", .90, 12), ("m3", 1.10, 13)): V(n, VX.N[n], nov, {"chorus": 9}, [], .4, sd, .7, formant=f_, enMap=None, **SOFT)
    V("voc2", VX.N["voc2"], nov, {"chorus": 10, "pre": 8, "bridge": 7}, [], .3, 4, .6, formant=1.0, enMap=None, **SOFT); V("voc3", VX.N["voc3"], nov, {"chorus": 10}, [], .3, 14, .6, formant=1.06, enMap=None, **SOFT)
    if W("hum") and HU_: VX.sing("hum", HU_, VO, nov, {"bridge": 8}, [], human=.15, more=dict(draw=[]) | EN | dict(formant=1.0, enMap=None))
# ============ 混ぜる（左右・高さ・手前と奥の場所） ============
LOUD = {"扉": -16.5, "前奏": -11.0, "店": -13.6, "売りたい": -12.8, "サビ1": -10.2, "かけ声1": -10.4, "はかり": -14.6, "せり": -11.8, "サビ2": -9.8, "ささやき": -16.2, "たましい": -15.6, "いや": -16.8, "サビ3": -9.5, "かけ声2": -10.0, "外": -15.2}
SHAPE = [(0, 0)] + ([(AT["店"] * 4 - .2, 0), (AT["店"] * 4, 2.6), ((AT["店"] + 2) * 4, 2.2), ((AT["店"] + 5) * 4, 0)] if ON("店") else [])      # 前奏から歌に入る所で、急に小さく聞こえないように
KTGT = [-1.5, 0, -4.0, -6.5, -6.5, -7.5, -11.0, -12.5, -16]; TOP = 0.0; MONO = 130; KICKS = ("kt", "ki", "nk"); BASSES = ("ab", "fb", "hb", "sub"); LEADS = {"前奏": ["rf"], "*": []}; SKIP = ("mel", "rfm", "abm", "ktm"); FADE = 2.4; RAMP = .02; LUFS = -13.5; DESC = "仮（重音テト・英語。有名になりたくて、悪魔の質屋へ たましいを売りに行ったら、高すぎて、だれにも買えなかった女の子の歌）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", 1500, .8, a + 2)) if vocal else {}
    ROT = [(0, .45)] + ([((AT["はかり"] + 2) * 4 - .3, .45)] + [((AT["はかり"] + 2) * 4 + i, .85 * np.cos(np.pi * i / 2)) for i in range(9)] + [((AT["はかり"] + 4) * 4 + .5, .45)] if ON("はかり") else [])      # 針が、左右を回る
    C = {"kt": d(lv=-17.2, tr=(2.5, 0), peak=16, rm=-26, pl=-30), "ki": d(lv=-18.5, tr=(2, 0), peak=16, rm=-24, pl=-26), "kh": d(lv=-24.5, w=.8, tr=(2, 0), peak=16, rm=-26, pl=-30), "st": d(lv=-21.0, eq=[H(170), ("hs", 7000, 1)], tr=(2, 0), peak=16, rm=-22, pl=-22), "nk": d(lv=-18.5, eq=[H(34)], tr=(2, 0), peak=16, rm=-24, pl=-26), "gk": d(lv=-18.5, tr=(2, 0), peak=16, rm=-22, pl=-24),
         "rf": d(lv=-19.5, eq=[H(95), ("pk", 420, -1.5, .9), ("pk", 3000, -1.0, .9)], w=1.15, duck=1.8, rm=-26, pl=-26, **vk(1700, 4)), "al": d(lv=-22.5, eq=[H(230), ("pk", 3200, -1.0, .9)], pan=.22, duck=.5, rm=-22, pl=-16, hl=-22), "ab": d(lv=-18.0, eq=[H(36), ("pk", 190, -1.5, .9)], comp=(-3, 3, 8, 90), w=.4, lo=150, duck=2.6), "fb": d(lv=-19.5, eq=[H(36), ("pk", 190, -1.5, .9)], comp=(-3, 3, 8, 90), w=.5, lo=150, duck=2.8), "hb": d(lv=-18.5, eq=[H(36), ("pk", 190, -1.5, .9)], comp=(-3, 3, 8, 90), w=.5, lo=150, duck=2.4), "sub": d(lv=-23.0, eq=[H(25), ("lpf", 170)], duck=3.5, w=0), "wb": d(lv=-26.5, eq=[H(60)], w=1.1, duck=2, pl=-26),
         "ss": d(lv=-20.5, eq=[H(210), ("pk", 420, -2.5, .9), ("pk", 3000, -1.0, .9), ("hs", 9000, -1)], w=1.75, duck=3.2, rm=-24, pl=-19, hl=-25, **vk(2300, 5)), "hs": d(lv=-21.0, eq=[H(210), ("pk", 420, -2, .9), ("pk", 3200, -1.5, .9)], w=1.5, duck=2.5, rm=-24, pl=-21, hl=-27, **vk(2300, 5)), "pc": d(lv=-24, eq=[H(300), ("pk", 500, -1.5, 1)], w=1.5, duck=1.5, rm=-22, pl=-17, hl=-23, **vk(2300, 4)),
         "pd": d(lv=-25, eq=[H(200), ("pk", 350, -2, 1)], w=1.6, duck=1.2, pl=-16, hl=-14, **vk(2300, 3)), "dp": d(lv=-25, eq=[H(90), ("pk", 300, -1.5, 1)], w=1.1, pl=-18, hl=-16), "cho": d(lv=-25, eq=[H(160), ("pk", 500, -2, 1)], w=1.8, duck=1, pl=-15, hl=-14, **vk(2000, 4)), "wk": d(lv=-23.5, eq=[H(150), ("pk", 350, -1.5, 1)], w=1.5, pl=-17, hl=-17, **vk(2000, 4)),
         "sp": d(lv=-23.5, eq=[H(260)], pan=-.35, w=1.3, duck=.8, rm=-22, pl=-15, hl=-18, **vk(2500, 3)), "gp": d(lv=-24.5, eq=[H(350)], pm=ROT, w=1.2, duck=.5, pl=-14, hl=-16, **vk(2500, 3)), "be": d(lv=-26.5, eq=[H(450), ("pk", 3400, -1.5, 1), ("hs", 9000, -1.5)], w=1.4, pl=-13, hl=-13), "gl": d(lv=-28, eq=[H(450), ("hs", 9000, -2)], w=1.3, pl=-12, hl=-9),
         "wd": d(lv=-22.5, eq=[H(150), ("pk", 380, -1.5, 1)], pan=-.25, w=1.1, rm=-20, pl=-20, hl=-26, **vk(1800, 4)), "pn": d(lv=-20.5, eq=[H(140), ("pk", 330, -2.5, 1), ("hs", 5000, 2.0)], w=1.1, duck=1.0, rm=-22, pl=-22, hl=-27, **vk(2200, 4)), "fp": d(lv=-20.0, eq=[H(65), ("pk", 330, -1.5, 1), ("hs", 6000, 2.5)], w=.8, rm=-22, pl=-20, hl=-22, **vk(2000, 2)), "mb": d(lv=-22.5, eq=[H(380), ("pk", 3400, -1.5, 1)], pan=.12, pl=-14, hl=-15), "ht": d(lv=-22, eq=[H(30)]),
         "gv": d(lv=-20.5, peak=19, rm=-16, pl=-16, hl=-22), "bl": d(lv=-25, peak=18, eq=[("hs", 8000, -2)], rm=-20, pl=-17, hl=-18), "cup": d(lv=-31, peak=20, rm=-18, pl=-18, hl=-22), "lat": d(lv=-28, peak=20, rm=-18, pl=-22), "muf": d(lv=-20.5, eq=[H(32)], rm=-18), "im": d(lv=-20.5, eq=[H(28), ("hs", 6000, -4)], w=.8, hl=-26), "_verbduck": dict(pl=2.5, hl=2.5, rm=.5)}
    for n, D in {"かけ声1": dict(rf=1.0), "かけ声2": dict(rf=1.0), "前奏": dict(rf=1.0), "サビ2": dict(rf=-1.0, sub=-1.5), "サビ1": dict(sub=-2.5, fb=-.8), "サビ3": dict(rf=-2.0, ss=-.5, sub=-3.0, fb=-.8), "外": dict(mb=2.0, sub=-5.0), "たましい": dict(sub=-3.0), "せり": dict(ab=-3.0, sub=-5.0), "扉": dict(mb=2.5)}.items():
        for q_, g_ in D.items(): C[q_].setdefault("au", {})[n] = g_
    if not vocal: C["mel"] = d(lv=-18)
    return C
VOX = dict(vx=VX, main="voc", space=18.0, lift=[((AT[n] + a) * 4 - .1, (AT[n] + z_) * 4 - .4, 1.0) for n, a, z_ in (("かけ声1", 0, 8), ("かけ声2", 0, 7), ("サビ2", 8, 16)) if ON(n)], duo=[("dv", 1.0, .25, .1), ("b1", .5, -.55, .12), ("b2", .5, .55, .12), ("b3", .5, -.15, .30), ("g1", -9.0, -.6, .25), ("g2", -9.5, .6, .25), ("g3", -11.0, 0.0, .4), ("low", -10.0, 0.0, .5), ("dbl1", -12.5, -.85, .2), ("dbl2", -12.5, .85, .2), ("hum", -2.5, 0.0, .15)], hold=2.0, bright=0, ds=0, back=[("voc2", 11.0, .75), ("voc3", 12.5, .85), ("m1", 9.0, .8), ("m2", 9.5, .9), ("m3", 11.0, .95)],
           target={"*": 5.2, "前奏": 5.4, "店": 7.0, "売りたい": 6.2, "サビ1": 5.4, "かけ声1": 5.4, "はかり": 7.5, "せり": 6.5, "サビ2": 5.5, "ささやき": 9.5, "たましい": 8.5, "いや": 9.0, "サビ3": 5.5, "かけ声2": 5.4, "外": 8.5}, wetduck=6.0,
           plate={"*": -24, "前奏": -25, "店": -32, "売りたい": -25, "かけ声1": -23.5, "はかり": -28, "せり": -26, "ささやき": -24, "たましい": -22, "いや": -18, "かけ声2": -23, "外": -22}, hall={"*": -33, "前奏": -36, "店": -42, "売りたい": -33, "かけ声1": -33.5, "はかり": -34, "せり": -33, "ささやき": -30, "たましい": -28, "いや": -24, "かけ声2": -32, "外": -28})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "fx": custom(sys.argv[2:]); sys.exit()
songrun.main(globals())
