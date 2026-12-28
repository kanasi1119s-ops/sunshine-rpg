#!/usr/bin/env python3
# U17-66「ネオンテトラ」（仮）— 重音テト（キュート）の Kawaii future bass。158（スネアは半分の速さ）。180小節・約4分37秒。
# 2026-12-28 人間「とりあえず、明日の深夜2時まてひたすら曲作って。」→ 09:26「曲のレベル低すぎ」を受けて、旋律・歌詞・伴奏を一から書き直した版
#   直した所: 歌の1句を長く（1.4秒 → 2.8秒ほど）・小節をまたぐ・同じ短い形をすぐくり返す（くろい くろい／あおい あおい）・同時に鳴るパートをふやす・曲1の弾き方を使う
#   旋律の癖は、旭さんの打ち込みの旋律を測って合わせた: 同じ音のくり返し 約3割・5半音以上の跳び 約2割・小節の前から入る
# 物語: 光る魚が千匹まわる水そう。1匹だけ、光らない「わたし」。お客さんの指は、わたしの所でとばす。ほかの子は、えさも食べない。となりの子に触れたら、ひれが、すりぬけた。
#   閉館の夜、千の光が、いちどに消える。残ったのは、わたしだけ。みんなは光で、わたしは体だった。夜まわりの人の、小さな灯りが届いたとたん、背中に青い線が走る（この魚の青は、当たった光をはね返す色）。
#   こんどは、きみの指が、わたしの所で止まる。つぎの朝、となりに小さな影が来て、ひれが、ふれた。すりぬけない。 曲名の言葉は、歌わない。
# この曲だけのもの:
#   ① 群れは、4つの調（ニ→ヘ→変イ→ロ）を、同じ形のまま、いっせいに動く。向きを変えるたびに、しん、となって、おくれて1音だけ鳴る。その音（ラ・ド・ミ♭・ファ♯）は、前の調にも次の調にもいる音
#   ② 最後のサビでは、その4つの音を、わたしが先に歌う（まわれ・まわれ・まわれ・まわれ）。群れは、あとからついてくる
#   ③ サビは「くろい くろい」→「あおい あおい」。同じ節・同じ母音の形で、短3度高くなる。「だれの だれの 指も とばす」→「きみの きみの 指が 止まる」
#   ④ うつした光＝電子の音。本物＝生の音。1つめのサビは電子の音だけ、最後のサビは、生のドラム・ベース・ピアノ・アコギが入る。光らない1匹は、はじめからずっと、小さなピアネット
# 使わないもの: クラップ・上がっていく効果音・まるいプラック（ポコポコ鳴る音）・歌をなぞるリード・オーケストラの楽器
# 使い方: python3 u17_66_neontetra.py sing [voc・dbl1・dbl2・voc2・voc3・eco] | render [パート…] | mix 出力.flac [bgm] | scenes 曲.flac | loo 場面 | clash | json 出力.json
from pk_lib import *
TITLE = "ネオンテトラ（仮）"; BPM = 158
SC = [("千匹", 8), ("泳ぎだす", 8), ("ガラスの海", 20), ("まわれ", 8), ("黒い穴", 16), ("のこり", 4), ("すりぬけた", 16), ("一糸みだれず", 16), ("消灯", 14), ("暗い水", 12), ("灯り", 8), ("青い線", 16), ("あと", 4), ("最後", 16), ("ついてくる", 4), ("ふれた", 10)]
KIND = {"千匹": "intro", "泳ぎだす": "intro", "ガラスの海": "verse", "まわれ": "pre", "黒い穴": "chorus", "のこり": "solo", "すりぬけた": "verse", "一糸みだれず": "solo", "消灯": "pre", "暗い水": "bridge", "灯り": "bridge", "青い線": "chorus", "あと": "solo", "最後": "chorus", "ついてくる": "chorus", "ふれた": "outro"}
k = Kit(BPM, SC, KIND, "/tmp/song66b", seed=166, sw16=.03, tail=4.5); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z; nm = songvoc.nm
for n, p in dict(kt=20, dr=19, pc=21, hk=17, sub=36, bs=38, b2=40, rb=29, ss=79, s2=79, fc=80, pop=115, wk=100, ky=93, pno=62, pad=84, cho=86, dp=85, oj=91, f1=81, f2=81, sq=97, bell=83, chp=87, sl=89, gl=114, un=73, un2=73, ag=55, eg=42, hb=121, wd=117, ts=80, mel=88).items(): s.use(n, p)
for n in ("ss", "s2"): s.use(n, 79, opt=dict(pump=0, close=1))      # 音の中のへこみ（拍ごとに深く下がる）を外した。見本のへこみは 1.5〜2.4dB だけ
for n in ("f1", "f2"): s.use(n, 81, opt=dict(echo=0))
for n, p in (("chp", 87), ("sl", 89), ("sq", 97)): s.use(n, p, opt=dict(echo=0))      # やまびこは使わない（人間の好み）
CB = "Emaj9 F#/E|D#m7 G#7/C|C#m9 Em6|B/D# A7#11|Gmaj9|A6|G#m9|C#9 F#13|Emaj9 F#/E|D#m7 G#7b9|C#m9 Em6|B/D# Emaj7|Emaj9|D#m7|C#m9|F#9sus4"
HD = "Gmaj9 A/G|F#m7 B7/D#|Em9 Gm6|D/F# C7#11"
k.chords({"千匹": "Dmaj9|Dmaj9|Fmaj9|Fmaj9|Abmaj9|Abmaj9|Bmaj9|Bmaj9", "泳ぎだす": HD + "|Gmaj9 A/G|F#m7 B7b9|Em9 Gm6|A7sus4", "ガラスの海": "Bm9|Gmaj9|D/F#|A6|Em9|F#m7|Gmaj9|Gm6|Bm9|Gmaj9|D/F#|A6|Em9|F#m7|Gmaj9|Gm6|Bbmaj9|A7sus4|Bm9|Bm9",
          "まわれ": "Gmaj9|A6|F#m7|Bm9|Em9|C#m7b5|F#9sus4|F#9sus4", "黒い穴": CB, "のこり": "Gmaj9|A6|Bmaj9|Bmaj9", "すりぬけた": "C#m9|Amaj9|E/G#|F#m9|C#m9|Amaj9|F#m9|Am6|E/G#|C#m9|Amaj9|F#m9|Am6|E/G#|Bbm9|Eb9sus4",
          "一糸みだれず": "Abmaj9|Abmaj9|Bmaj9|Bmaj9|Dmaj9|Dmaj9|Fmaj9|Fmaj9|Abmaj9|Bmaj9|Dmaj9|Fmaj9|Abmaj9 Bmaj9|Dmaj9 Fmaj9|Abmaj9|Abmaj9", "消灯": "Fm9|Dbmaj9|Cm7|Fm9|Bbm9|Bbm9|Dbmaj9|Eb9sus4|Db69|Db69|Db69|Db69|Db69|Db69",
          "暗い水": "G#m9|Emaj9|B/D#|F#6|G#m9|Emaj9|C#m9|F#9sus4|Emaj9|D#m7|C#m9|F#9sus4", "灯り": "Emaj9|Emaj9|D#m7|G#m9|C#m9|C#m9|Emaj9|F#9sus4",
          "青い線": HD + "|Bbmaj9|C6|Bm9|E9 A13|Gmaj9 A/G|F#m7 B7b9|Em9 Gm6|D/F# Gmaj7|Gmaj9|A6|Bm7|Gm6 A13", "あと": "Dadd9|Gmaj9 A/G|F#m7 B7/D#|Em9 A7sus4", "最後": HD + "|Bbmaj9|C6|Bm9|E9 A13|Gmaj9 A/G|G#m7b5 Gm6|D/F# B7b9|Em9 A13|Dadd9|Fmaj7|Abmaj7|Bmaj7",
          "ついてくる": "Dadd9|Gmaj9 A/G|Bbmaj9 C6|Dadd9", "ふれた": "Gmaj9|A/G|F#m7|Bm9|Em9|Gm6|D/F#|A7sus4|Dadd9|Dadd9"})
# ============ 歌（「~」＝前の小節の音をのばす。助詞の は・へ は わ・え） ============
SING = {
    "千匹": " | ".join(["r4"] * 8), "泳ぎだす": " | ".join(["r4"] * 7) + " | r3 F#4が.5 F#4ら.5",
    "ガラスの海": "F#4す.5 F#4の1 B4う.5 B4み.5 A4わ.5 r.5 F#4い.5 | F#4つ.5 F#4も.5 D5ま1 D5ん.5 B4い.5 B4ん.5 F#4せ.5 | F#4ん.5 F#4の.5 A4ひ1 D5か.5 D5り.5 B4が.5 r.5 | C#5む.5 C#5き.5 A4を.5 E5そ1 C#5ろ.5 B4え.5 A4る.5 | "
        "r.5 F#4わ.5 F#4た.5 F#4し.5 F#4の.5 B4せ.5 B4な.5 A4か.5 | F#4だ.5 F#4け1 r.5 D5な.5 C#5に.5 C#5も.5 A4な.5 | B4い1.5 r.5 B4い.5 B4ち.5 D5ば.5 D5ん.5 | Bb4う.5 Bb4し.5 G4ろ.5 G4で.5 D5ひ.5 D5と.5 Bb4い.5 Bb4き.5 | "
        "A4お.5 A4く.5 F#4れ.5 F#4る1 r1 F#4だ.5 | F#4れ.5 F#4か.5 F#4の1 B4ゆ.5 B4び.5 A4が.5 r.5 | A4さ.5 A4か.5 A4な.5 A4を.5 D5か.5 D5ぞ.5 C#5え.5 D5る.5 | r.5 E5ひ.5 E5と.5 C#5つ1 E5ふ.5 E5た.5 C#5つ.5 | "
        "B4と1 r.5 B4が.5 B4ら.5 D5す.5 D5を.5 B4な.5 | C#5ぞ.5 A4る1.5 r1 F#4わ.5 F#4た.5 | F#4し.5 F#4の.5 B4と.5 B4こ.5 B4ろ.5 A4で.5 r.5 D5ゆ.5 | D5び.5 D5わ.5 r.5 E5と.5 D5ば1 Bb4す1 | r.5 A4ま.5 A4る.5 A4で.5 D5こ.5 D5こ.5 C5だ.5 C5け.5 | r.5 D5あ.5 E5な.5 D5の.5 B4よ.5 A4う.5 A4に1 | r4 | r4",
    "まわれ": "D5ま.5 D5わ.5 B4れ1 D5ま.5 D5わ.5 B4れ1 | r.5 E5あ.5 E5い.5 C#5ず.5 C#5も.5 A4な.5 C#5し.5 A4に.5 | r.5 C#5だ.5 C#5れ.5 C#5も.5 E5が.5 E5ら.5 C#5す.5 C#5に.5 | r.5 D5ぶ.5 D5つ.5 D5か.5 F#5ら.5 D5な.5 B4い1 | r.5 B4わ.5 B4た.5 B4し.5 D5だ.5 D5け.5 B4が1 | r.5 C#5い.5 C#5つ.5 E5も.5 r.5 E5い.5 E5つ.5 G5も.5 | "
        "F#5か.5 F#5た.5 E5い.5 C#5か.5 C#5べ.5 C#5に.5 r1 | r.5 B4ぶ.5 C#5つ.5 D#5か.5 F#5る1 r.5 F#4く.5",
    "黒い穴": "D#5ろ1 D#5い.5 F#4く.5 C#5ろ1 C#5い.5 B4あ.5 | B4な.5 A#4が.5 G#4お1 F#4よ.5 F#4ぐ.5 r.5 F#4だ.5 | D#5れ1 D#5の.5 F#4だ.5 C#5れ1 C#5の.5 B4ゆ.5 | B4び.5 C#5も.5 D#5と1 E5ば.5 D#5す1.5 | B4お.5 B4な.5 B4じ.5 D5み1 B4ず.5 A4を.5 B4の.5 | C#5ん.5 C#5で.5 C#5い.5 E5る1 C#5の.5 B4に.5 C#5ど.5 | "
        "D#5う.5 D#5し.5 D#5て.5 F#4わ1 D#5た.5 E5し.5 D#5に.5 | C#5い.5 B4ろ.5 C#5が.5 C#5な.5 A#4い1.5 F#4ひ.5 | D#5か1 D#5れ.5 F#4ひ.5 C#5か1 C#5れ.5 B4い.5 | B4の.5 A#4る.5 G#4た1 F#4び.5 F#4に.5 r.5 F#4よ.5 | D#5る1 D#5の.5 F#4よ.5 C#5る1 C#5の.5 B4い.5 | B4ろ.5 C#5に.5 D#5も1 E5ど.5 D#5る1 r.5 | "
        "r.5 D#5ま.5 D#5わ.5 B4れ1 r.5 D#5ま.5 D#5わ.5 | A#4れ1.5 r.5 C#5つ.5 C#5い.5 A#4て.5 F#4い.5 | G#4く.5 G#4よ1.5 r.5 E4お.5 E4く.5 G#4れ.5 | G#4て.5 B4ま.5 B4わ.5 C#5れ2.5",
    "のこり": "~1 r3 | r4 | r4 | r4",
    "すりぬけた": "r.5 G#4え.5 G#4さ.5 G#4の.5 B4じ.5 B4か.5 G#4ん.5 G#4も.5 | r.5 C#5だ.5 C#5れ.5 B4も.5 C#5こ.5 E5な1 C#5い.5 | r.5 B4お.5 B4な.5 B4か.5 E5が.5 E5す.5 B4く.5 B4の.5 | A4わ.5 r.5 A4わ.5 A4た.5 C#5し.5 E5ひ.5 C#5と.5 C#5り.5 | r1 G#4と.5 G#4な.5 G#4り.5 G#4の.5 D#5せ.5 D#5な.5 | C#5か.5 C#5に1 r.5 E5ふ.5 E5れ.5 B4て.5 C#5み.5 | C#5た2 r1 C#5ひ.5 C#5れ.5 | C5が.5 r.5 E5お.5 E5と.5 C5な.5 C5く.5 r.5 A4す.5 | "
        "B4り.5 B4ぬ.5 E5け.5 E5た2.5 | r1 G#4つ.5 G#4め.5 G#4た.5 G#4く.5 E5も.5 E5な.5 | C#5く1 r.5 C#5あ.5 C#5た.5 C#5た.5 E5か.5 E5く.5 | C#5も.5 C#5な.5 A4く1 r1 E5ひ.5 E5か.5 | E5り.5 C5だ.5 C5け.5 C5が1 r.5 A4か.5 A4ら.5 | B4だ.5 B4を.5 E5ぬ.5 E5け.5 G#5た2 | r4 | r4",
    "消灯": "r.5 C5と.5 C5じ.5 Ab4る1 C5じ.5 C5か.5 Eb5ん.5 | C5の1 r.5 F4あ.5 Ab4か.5 C5り.5 C5が.5 r.5 | Eb5お.5 C5ち.5 G4る3 | r4 | Db5あ1 Db5お.5 Ab4が.5 r.5 C5き.5 C5え.5 F4る.5 | ~1 r3 | C5あ1 C5か.5 Ab4が.5 r.5 Eb5き.5 Eb5え.5 C5る.5 | ~1 r2 Ab4せ.5 Ab4ん.5 | Bb4の.5 Db5ひ.5 Db5か.5 Db5り.5 F5が1 r.5 F5い.5 | F5ち.5 Eb5ど.5 Db5に.5 r.5 F5き1 Eb5え1 | Db5る1 r3 | r4 | "
        "r1 Bb4わ.5 Bb4た.5 C5し.5 Bb4だ.5 Ab4け.5 Bb4が.5 | r.5 Ab4き.5 Bb4え.5 C5な.5 Eb5い2",
    "暗い水": "r2.5 F#4く.5 D#5ら1 | D#5い.5 F#4く.5 C#5ら1.5 C#5い.5 B4み1 | B4ず.5 A#4の.5 G#4な1 F#4か.5 F#4で1 r.5 | r3 F#4と1 | D#5く1.5 D#5ん.5 F#4と.5 C#5く1 C#5ん.5 | B4む.5 B4ね.5 C#5が.5 D#5う1 E5た.5 D#5う1 | r2.5 D#5み.5 D#5ん.5 D#5な.5 | C#5わ.5 r.5 B4ひ.5 B4か.5 G#4り1 r.5 B4わ.5 | "
        "B4た.5 G#4し.5 B4わ.5 D#5か.5 E5ら.5 D#5だ1 r.5 | F#4だ.5 F#4か.5 F#4ら.5 A#4ぶ.5 C#5つ.5 A#4か.5 C#5る1 | r.5 G#4だ.5 G#4か.5 G#4ら.5 B4い.5 D#5た.5 C#5い1 | ~1 r3",
    "灯り": "r1.5 F#4が.5 G#4ら.5 B4す.5 D#5の1 | ~1 r.5 C#5む.5 B4こ.5 G#4う1 r.5 | r.5 F#4ち.5 F#4い.5 A#4さ.5 C#5な.5 D#5あ1 C#5か.5 | B4り2 r1 D#5よ.5 D#5ま.5 | E5わ.5 D#5り.5 B4の1 r.5 G#4き.5 B4み.5 D#5が.5 | E5の1 D#5ぞ.5 B4い.5 G#4て1.5 r.5 | r1 F#4い.5 F#5た2.5 | ~1.5 r2 A4あ.5",
    "青い線": "F#5お1 F#5い.5 A4あ.5 E5お1 E5い.5 D5せ.5 | D5ん.5 C#5が.5 B4は1 A4し.5 A4る.5 r.5 A4き.5 | F#5み1 F#5の.5 A4き.5 E5み1 E5の.5 D5あ.5 | D5か.5 E5り.5 F#5ひ1 G5と.5 F#5つ1.5 | D5ひ.5 D5と.5 D5り.5 F5で1 D5ひ.5 C5か.5 D5る.5 | E5わ.5 E5け.5 E5じゃ.5 G5な1 E5い.5 D5ん.5 E5だ.5 | F#5て.5 F#5ら.5 F#5さ.5 A4れ1 F#5て.5 G5う.5 F#5ま.5 | E5れ.5 D5る.5 E5い1 C#5ろ1.5 A4ほ.5 | "
        "F#5か1 F#5の.5 A4ほ.5 E5か1 E5の.5 D5ひ.5 | D5か.5 C#5り.5 B4よ1 A4り.5 A4も.5 r.5 A4き.5 | F#5み1 F#5の.5 A4き.5 E5み1 E5の.5 D5ゆ.5 | D5び.5 E5が.5 F#5と1 G5ま.5 F#5る1 r.5 | r.5 D5わ.5 D5た.5 D5し.5 B4わ1 r.5 D5こ.5 | E5こ.5 E5に1 r.5 E5こ.5 F#5こ.5 E5に1 | r.5 D5い.5 F#5る1 F#5よ2 | ~2 r2",
    "あと": "r4 | r4 | r4 | r3.5 A4あ.5",
    "最後": "F#5お1 F#5い.5 A4あ.5 E5お1 E5い.5 D5せ.5 | D5ん.5 C#5が.5 B4の1 A4び.5 A4る.5 r.5 A4き.5 | F#5み1 F#5の.5 A4き.5 E5み1 E5の.5 D5こ.5 | D5え.5 E5が.5 F#5と1 G5ど.5 F#5く1.5 | D5く.5 D5ら.5 D5い.5 F5よ1 D5る.5 C5を.5 D5お.5 | E5よ.5 E5い.5 E5だ.5 G5こ1 E5と.5 D5も.5 r.5 | F#5わ.5 F#5た.5 F#5し.5 A4の1 F#5い.5 G5ろ.5 F#5に.5 | E5か.5 D5わ.5 E5る2.5 A4だ.5 | "
        "F#5れ1 F#5の.5 A4だ.5 E5れ1 E5の.5 D5め.5 | D5に.5 C#5も.5 B4と1 A4ま.5 A4る.5 r.5 A4き.5 | F#5み1 F#5の.5 A4き.5 E5み1 E5の.5 D5と.5 | D5な.5 E5り.5 F#5に1 G5い.5 F#5る1 r.5 | r1 F#4ま.5 F#4わ.5 A4れ2 | ~.5 r.5 A4ま.5 A4わ.5 C5れ2 | ~.5 r.5 C5ま.5 C5わ.5 Eb5れ2 | ~.5 r.5 D#5ま.5 D#5わ.5 F#5れ2",
    "ついてくる": "~4 | r4 | r4 | r4",
    "ふれた": "r1 B4つ.5 B4ぎ.5 B4の.5 D5あ.5 F#5さ1 | ~1 r.5 C#5ち.5 C#5い.5 A4さ.5 B4な.5 C#5か.5 | E5げ.5 C#5が1.5 r.5 A4と.5 A4な.5 A4り.5 | D5に.5 r.5 D5く.5 B4る2.5 | r1 B4ひ.5 B4れ.5 D5が1 r.5 G5ふ.5 | E5れ.5 D5た3 r.5 | r4 | r.5 D5す.5 D5り.5 B4ぬ.5 D5け.5 E5な.5 A4い1 | ~3 r1 | r4"}
NOTES = k.sung(SING); k.lead(NOTES)
# 歌のかけら: 歌のない山は、本物の歌声を短く切ったもので、フックを歌う（2016年ごろからの Kawaii future bass の定番の作り方。歌詞の「あおい」の母音だけを使う）
VCH = []
def vc(b, t, syl, tr=0):
    X = t.split(); I = [i for i, x in enumerate(X) if x != "."]; y = syl.split()
    for n_, i in enumerate(I): VCH.append((b * 4 + i * .25, min(.75, ((I[n_ + 1] if n_ + 1 < len(I) else len(X)) - i) * .25), n2m(X[i]) + tr, y[n_ % len(y)]))
H1, H2 = "F#5 . . F#5 F#5 . A4 . E5 . . E5 E5 . D5 .", "D5 . C#5 . B4 . . B4 A4 . A4 . . . A4 ."
for i, t_ in enumerate((". . . . F#5 . . F#5 F#5 . A4 . E5 . . .", "E5 . D5 . D5 . C#5 . B4 . . . A4 . A4 .", ". . A4 . F#5 . . F#5 F#5 . A4 . E5 . . .", "E5 . D5 . E5 . F#5 . G5 . F#5 . . . . .", ". . A4 . F#5 . . F#5 F#5 . A4 . E5 . . .", "E5 . D5 . D5 . C#5 . B4 . . . A4 . A4 .", ". . A4 . F#5 . . F#5 F#5 . A4 . E5 . . .")): vc(AT["泳ぎだす"] + i, t_, ("お お い あ お", "い あ お い あ お い", "あ お お い あ お", "い あ お い お い")[i if i < 4 else (2, 1, 2)[i - 4]])
for i in range(4): vc(AT["のこり"] + i, (". . . . D5 . F#4 . B4 . . . A4 . . .", "E5 . . E5 . . A4 . C#5 . . . B4 . . .", "F#5 . . F#5 . . C#5 . D#5 . . . A#4 . . .", "F#5 . . . . . . . . . . . . . . .")[i], "お い あ お い")
for i, t_ in enumerate((H1, H2, H1, "D5 . E5 . F#5 . . . . . . . . . . .")): vc(AT["あと"] + i, t_, ("お お い あ お お い あ", "お い あ あ い お い", "お お い あ お お い あ", "お い あ")[i])
for i, t_ in enumerate((". . F#5 . . . F#5 . A4 . E5 . . . E5 .", ". . D5 . C#5 . B4 . . . A4 . A4 . . .", ". . F5 . . . F5 . A4 . E5 . . . E5 .")): vc(AT["ついてくる"] + i, t_, ("お い あ お い", "お い あ お い", "お い あ お い")[i])
k.LD += [(b, b + L, p) for b, L, p, _ in VCH if L >= .45]      # 和音は、フックの音とも、半音でぶつからない形にする
KD, KB, KE, KA = {2, 4, 6, 7, 9, 11, 1}, {11, 1, 3, 4, 6, 8, 10}, {4, 6, 8, 9, 11, 1, 3}, {8, 10, 0, 1, 3, 5, 7}
# ============ 道具 ============
def dr(st, b, v=1.0, **K): s.dr(st, b, v=v, **K)
def avd(b, i, n): return tuple({p_ % 12 for x, y, p_ in k.LD if min(y, b * 4 + (i + 1) * 4 / n) - max(x, b * 4 + i * 4 / n) > .4})
def V4(b, i=0, lo=57, hi=76): q = k.cs(b); return k.voice(q[min(i, len(q) - 1)], "ss", lo, hi, 4, False, avd(b, i, len(q)))
def ch(st, b, pat, v, gate=.9, up=0, n=4, **o):
    """どのパートも同じ置き方（半音のにごりを作らない）。up=12 は1オクターブ上（下の和音と半音でとなり合う音は抜く）"""
    q = k.cs(b); w = len(pat) // len(q)
    for i in range(len(q)):
        A = V4(b, i); P = [p + up for p in A[-n:] if not up or not any(abs(p + up - r) == 1 for r in A)]; p = "." * (i * w) + pat[i * w:(i + 1) * w]
        if set(p) - {".", "_"} and P: s.comp(st, b, P, p, v=v, gate=gate, **o)
HOLD = lambda b: "O_______________" if len(k.cs(b)) == 1 else "O_______O_______"
Q7 = lambda c: {"Gmaj9": "Bm7", "Emaj9": "G#m7", "Amaj9": "C#m7", "C6": "C", "E9": "E7", "A13": "A7", "Gm6": "Gm", "C7#11": "C7", "B7b9": "B7", "A/G": "A7", "B7/D#": "B7", "D/F#": "D", "F#/E": "F#7", "G#7/C": "G#7", "Em6": "Em", "B/D#": "B", "A7#11": "A7", "A6": "A", "C#9": "C#7", "F#13": "F#7", "G#7b9": "G#7", "E/G#": "E", "Am6": "Am", "F#6": "F#", "Db69": "Db", "G#m7b5": "G#m7b5"}.get(c, c.replace("maj9", "maj7").replace("m9", "m7").replace("add9", "").replace("9sus4", "7").replace("7sus4", "7"))
def me(st, b, src, key, v, lo=57, hi=81, half=True, bars=2):
    """旭さんの曲1の弾き方（右手）。half＝1小節ぶんを2小節にのばして写す"""
    s.s1(st, b, src, [" ".join(Q7(x) for x in k.cs(b + e)) for e in range(bars)], key, "R", v, 0, lo, hi, half=half)
AGS = {"Gmaj9": "3-x-0-2-0-2", "A/G": "3-0-2-2-2-x", "F#m7": "2-4-2-2-2-2", "B7/D#": "x-x-1-2-0-2", "Em9": "0-2-0-0-0-0", "Gm6": "3-x-2-3-3-x", "D/F#": "2-0-0-2-3-2", "C7#11": "x-3-2-3-x-2", "C6": "x-3-2-2-1-0", "Bbmaj9": "x-1-0-2-1-1", "Bm9": "x-2-4-2-3-2", "E9": "0-2-0-1-0-2", "A13": "5-x-5-6-7-x", "B7b9": "x-2-1-2-1-2", "Gmaj7": "3-2-0-0-0-2", "Dadd9": "x-0-0-2-3-0", "A7sus4": "0-0-2-0-3-0", "A6": "x-0-2-2-2-2", "Bm7": "x-2-4-2-3-2", "G#m7b5": "4-x-4-4-3-x"}
eg, ag = s.gtr("eg", 1661), s.gtr("ag", 1662); RG = np.random.default_rng(66)
def aco(b, pat, v):
    """手を止めない8分のかき鳴らし。1回ごとに、弦の数と強さを変える"""
    q = k.cs(b); w = 16 // len(q)
    for i, c in enumerate(q):
        sh = AGS[c]; L = sorted(ag.fr(sh), reverse=True); p = "." * (i * w) + pat[i * w:(i + 1) * w]; I = [j for j, x in enumerate(p) if x != "."]
        for n_, j in enumerate(I):
            x = p[j]; nx = I[n_ + 1] if n_ + 1 < len(I) else (i + 1) * w; only = L if x == "D" else L[:4] if x == "d" and RG.random() < .5 else L[-4:]; ag.strum(b * 4 + j / 4, (nx - j) / 4 * .97, sh, "D" if x in "Dd" else "U", v * {"D": 1.1, "d": .86, "u": .72}[x] + RG.normal(0, 2), .010, only=only)
def hop(b, pat, v=84, lo=62, hi=78):
    """跳ぶシンセ: 声部の番号（0〜2）、^ 1オクターブ上、+ 2音の和音"""
    o = []
    for j, t in enumerate(pat.split()):
        if t == ".": o.append("."); continue
        T = sorted(k.voice(k.at(b * 4 + j * .25 + 1e-6), "hop", lo, hi, 3)); p = T[int(t[0]) % 3] + (12 if "^" in t else 0); o.append(nm(p) + ("," + nm(T[(int(t[0]) + 1) % 3] + (12 if "^" in t else 0)) if "+" in t else ""))
    s.six("oj", b, " ".join(o), v=v, d=.2, hi=hi - 2)
HP = ("0 0^ 0 . 1 1^ . 1 . 2 2^ . 0 0^ 0^ .", "0 0^ . 0 1 . 1^ 1 2+ . 2^+ . 2+ . 0 0^", ". 0 0^ . 1 1^ 1 . 2 . 2^ 2 . 1^ 1 .", "0 . 0^ 0 . 1^ 1 . 2+ 2^+ . 2+ . 2^+ 2+ 2^+", "2 2^ . 1 1^ . 0 0^ . 0 . 1 1^ . 2 .", "0+ . 0^+ . . 1 1^ . 2 2^ . 2 1 . 1^ .")
def school(a, e, v=80, ctr=79, amp=7, per=4.0, ph=0.0, mask="x" * 16, lo=64, hi=93, late=.5, d=.42, st=("f1", "f2", "sq", "f2")):
    """群れ: 4匹が、同じ道を、少しずつおくれて泳ぐ。向きを変えるたびに、並び順も入れかわる"""
    n = int(round((e - a) * 4)); R = s.R("school", a, e); last = {}
    for j in range(n):
        if mask[j % len(mask)] == ".": continue
        t = a + j * .25; q = j // 4; i = ((0, 2, 1, 3), (3, 1, 2, 0), (1, 3, 0, 2), (2, 0, 3, 1))[(q // 2) % 4][j % 4]; u = t - a - i * late
        x = ctr + amp * np.sin(2 * np.pi * u / per + ph) + amp * .35 * np.sin(2 * np.pi * u / (per * .37) + 1.3) + (-4, 3, 0, 7)[i]; P = pcs(k.at(t + 1e-6)); C = sorted((p for p in range(lo, hi + 1) if p % 12 in P), key=lambda p: abs(p - x)); p = C[0] if C[0] != last.get(i) or len(C) < 2 else C[1]; last[i] = p
        s.add(st[i], t + R.normal(0, .003), d, p, v + (7 if j % 4 == 0 else 0) + 6 * np.cos(2 * np.pi * u / per + ph) + R.normal(0, 4))
def run(b, q, t, v=88, st=("f1", "f2")): [s.add(st[j % 2], b * 4 + q + j * .25, .6, n2m(p), v - j * 2) for j, p in enumerate(t.split())]
def un(beat, p, d=.5, v=78, st="un"): s.add(st, beat, d, n2m(p) if isinstance(p, str) else p, v)
def big(st, b, beat, d, ps, v): [s.add(st, b * 4 + beat, d, n2m(p), v) for p in ps.split()]
def arp(b, order, v, pos=6):
    c_ = k.ch(b); f = eg.fr(AGS[c_] if c_ == "Gmaj9" else k.shape({"G#m9": "G#m7", "Emaj9": "Eadd9"}.get(c_, c_), pos=pos)); on = sorted(f, reverse=True); up = on[-4:]
    for i, x in enumerate(order):
        if x != ".": st = on[0] if x == "0" else up[(int(x) - 1) % len(up)]; eg.note(b * 4 + i * .5, min(2.2, 4 - i * .5), st, f[st], v + (8 if i % 4 == 0 else 0) + RG.normal(0, 3))
def subs(b, v=90, two=True, d=1.9): s.add("sub", b * 4, d if two else 3.7, k.rt(k.ch(b, 0), 26), v); two and s.add("sub", b * 4 + 2, d - .1, k.rt(k.ch(b, 1), 26), v - 2)
TURN = ("A4", "C5", "Eb5", "F#5"); WALL = ("D3 A3 C#4 E4 F#4", "F3 C4 E4 G4 A4", "Ab3 Eb4 G4 Bb4 C5", "B3 F#4 A#4 C#5 D#5")
SP = ("O__O__O_O__O__O_", "O__O__O___O_O_O_", "O__O__O_O__O__O_", "O__O____O__O____", "O_______O_______", "O_______O___O___", "O_______O_______", "O_O_O_O_........", "O__O__O_O__O__O_", "O__O__O___O_O_O_", "O__O__O_O__O__O_", "O__O____O_O_O___")
FP = ("..O___O___O___O_", "..O___O_..O___O_", "..O___O___O___O_", "..O___..O_____..", "O_______________", "O_______________", "O_______________", "O_______........", "..O___O___O___O_", "..O___O_..O___O_", "..O___O___O___O_", "..O___..O_____O_")
KK = ("O.....O...O.....", "O..O......O..O..", "O.....O...O.....", "O..O..O...O.....", "O...O...O...O...", "O...O...O...O...", "O...O...O...O...", "O...O...O.......", "O.....O...O.....", "O..O......O..O..", "O.....O...O.....", "O..O..O...O.....")
SS_ = ("........O.......", "........O......-", "........O.......", "........O...o.oo", "....O.......O...", "....O.......O..-", "....O.......O...", "....O...o.o.....", "........O.......", "........O......-", "........O.......", "........O...oooo")
BL = ("r-----r-r-----r-", "r-----..r---r-i-", "r-----r-r-----r-", "r---r---r---....", "r-----------r-r-", "r-----r-----..i-", "r-----------r-r-", "r-------........", "r-----r-r-----r-", "r-----..r---r-i-", "r-----r-r-----r-", "r---r---r-r-r-..")
# ============ 1. 千匹（4つの調を、いっせいに。しん、となって、1音だけおくれて → 全員でサビの節） ============
B = AT["千匹"]
for c in range(4):
    b = B + c * 2; school(b * 4, b * 4 + 5.0, v=80 + c * 3, ctr=77 + c * 1.5, amp=8, per=5.0, ph=(0, np.pi, .6, np.pi + .6)[c], mask=("xxxx.xxxxx.xxxxx.xxx", "xxx.xxxx.xx.xxxxxxxx", "x.xxxxx.xxxx.xxxxxxx", "x" * 20)[c]); big("pop", b, 5.0, .4, WALL[c], 94 + c * 3); big("s2", b, 5.0, .35, WALL[c], 78 + c * 4); un(b * 4 + 6.5, TURN[c], 1.3, 88)
    big("pad", b, 0, 4.9, WALL[c], 58 + c * 5); big("cho", b, 0, 4.9, WALL[c], 50 + c * 6); s.add("sub", b * 4, 4.9, k.rt(k.ch(b), 26), 78 + c * 5); s.add("sub", b * 4 + 5, .5, k.rt(k.ch(b), 26), 96); s.hit("kt", b * 4 + 5, "K", 92 + c * 6); c and s.hit("kt", b * 4 + 5, "S", 70 + c * 9); s.hit("dr", b * 4 + 5, "S", 66 + c * 8)
    if c >= 1: dr("pc", b, v=.7 + c * .07, K="o.....o...o.....", H=("..x...x...x...x.", "x.x.x.xxx.x.x.x.", "x.xxx.x.x.x.xxx.")[c - 1], S="........x......." if c >= 2 else "................"); dr("pc", b + 1, v=.7 + c * .07, K="o...............", H="x.x.............")
    if c == 3: dr("dr", b, H="x.x.x.x.x.xxx.xx", v=.8); s.dr("kt", b + 1, T3="............o.o.", T4="..............oo", v=.8)
# ---- サビの形（A＝電子だけ・B＝生の音もいっしょ・C＝いちばん厚い） ----
HT = (("x...x.x.x...x.x.", "x...x.x...x.x.xx"), ("x.x.x.xxx.x.x.x.", "x.x.x.x.x.xxx.xx"), ("x.xxx.x.x.xxx.x.", "x.x.x.xxx.xxx.xx"))      # 刻みは、サビごとに変える。1つのサビの中では、同じ2小節をくり返す
def chorus(b0, n, lv=0, real=False, src=(13, 14, 15, 18, 17, 20), key=KD, off=0, hook=False):
    """n 小節ぶん。lv 0〜2 で厚みを変え、off で型の並びをずらす（同じサビを、同じ編成・同じ型でくり返さない）"""
    for i in range(n):
        b = b0 + i; q = i % 12; j = q; mid = 4 <= q < 8; brk = q == 7; w = lv * 4
        ch("ss", b, SP[j], 94 + w, .86 if not mid else .97); ch("pop", b, SP[j].replace("_", "."), 90 + w, .5); lv and ch("s2", b, SP[j], 80 + w, .8 if not mid else .96, 12); ch("fc", b, FP[j], 88 + w); ch("cho", b, HOLD(b), 60 + w)
        k.bl("bs", b, BL[j], 98 + w, gate=1.0); k.bl("sub", b, BL[j], 92, gate=.98, lo=26)
        dr("kt", b, K=KK[j], S=SS_[j], v=1.0); s.dr("dr", b, S=SS_[j].replace("-", "."), v=.78); not mid and s.dr("dr", b, H=HT[off % 3][i % 2] if i % 4 != 3 else "x.x.x...x.x.xxxx", v=.9); s.dr("pc", b, SS=("...x......x.....", "......x....x....")[i % 2], v=.72)
        if mid: s.dr("kt", b, RD="x.x.x.x.x.x.x.x." if not brk else "x.x.x.x.........", v=.86)
        elif lv and q >= 8: s.dr("kt", b, RD="x...x...x...x..." if lv == 1 else "x.x.x.x.x.x.x.x.", v=.84)
        if not brk: hop(b, HP[(0, 1, 0, 3, 2, 2, 2, 2, 0, 1, 0, 3)[q]], (78 if q < 4 else 72 if mid else 84) + w + (6 if hook else 0))
        if real and not brk: aco(b, ("D.d.d.dud.d.D.du", "D.dud.d.D.d.dudu")[i % 2], 78 + w); s.add("pno", b * 4, 1.7, k.rt(k.ch(b, 0), 28), 90); s.add("pno", b * 4 + 2, 1.7, k.rt(k.ch(b, 1), 28) + 12, 82); ch("pno", b, ("O..O..O.O..O..O.", "O..O..O...O.O...")[i % 2], 86 + w, .85); k.bl("rb", b, BL[j], 94 + w, gate=.96)
        T = sorted(k.voice(k.ch(b), "g", 71, 88, 4)); R = s.R("g", b); not brk and [s.add(("f1", "f2")[(x + i) % 2], b * 4 + t, .5, T[y], 62 + R.normal(0, 4)) for x, (t, y) in enumerate((((.5, 1), (1.25, 3), (1.75, 2), (3.25, 0)), ((.75, 2), (1.0, 0), (2.0, 3), (2.25, 1)))[i % 2])]; i % 2 == 0 and s.add("bell", b * 4, 2.6, max(k.voice(k.ch(b), "bell", 81, 95, 2)), 76)
    for j, x in enumerate(src[:n // 2]): me("wk", b0 + j * 2, x, key, .86)
    s.tidy("wk", b0, b0 + n)
    for q in range(3, n, 4): s.dr("kt", b0 + q, T3=("............o.o.", ".........o......", "............o...")[(q // 4 + off) % 3], T4=(".............o.o", "...........o....", "..............oo")[(q // 4 + off) % 3], v=.8)
B = AT["泳ぎだす"]; chorus(B, 7, lv=1, src=(13, 14, 15), hook=True); s.hit("kt", B * 4, "C1", 112); s.hit("kt", (B + 4) * 4, "C2", 96)
for i, t in enumerate((". . . . F#5 . . . F#5 . A4 . E5 . . .", "E5 . D5 . D5 . C#5 . B4 . . . A4 . A4 .", ". . A4 . F#5 . . . F#5 . A4 . E5 . . .", "E5 . D5 . E5 . F#5 . G5 . F#5 . . . . .", ". . A4 . F#5 . . . F#5 . A4 . E5 . . .", "E5 . D5 . D5 . C#5 . B4 . . . A4 . A4 .", ". . A4 . F#5 . . . F#5 . A4 . E5 . . .")): s.six("chp", B + i, t, v=94, d=.34); i % 2 == 0 and s.six("gl", B + i, t, v=74, d=.36)
b = B + 7; ch("ss", b, "O...O...O.......", 98, .7); ch("pop", b, "O...O...O.......", 94, .7); [s.add("bs", b * 4 + t, .8, k.rt("A", 28), 104) for t in (0, 1, 2)]; s.add("sub", b * 4, 2.4, k.rt("A", 26), 92); s.dr("kt", b, K="O...O...O.......", S="O...O...O.......", v=.95); run(b, 2.0, "A5 E5 D5 A4", 80)
# ============ 2. ガラスの海 ============
B = AT["ガラスの海"]; KP = ("O_____o_..O_____", "O___..O_....O_o_", "O_____O_..o_O___", "..O_____O_..O___")
for i in range(20):
    b = B + i; h = i // 4; e = i >= 18; ch("ky", b, KP[(0, 1, 0, 3)[i % 4]], 68 + h * 3, .9, 0, 3); subs(b, 82 + h * 2, i % 2 == 1)
    if i < 18: dr("pc", b, v=.8 + h * .04, K=("o.....o...o.....", "o..o......o...o.")[i % 2] if i >= 2 else ("o...............", "o.........o.....")[i], S="........o......." if i >= 4 else "................", SS="........x......." if 0 < i < 4 else "................", H=("x.x.x.x.x.x.x.x.", "x.xxx.x.x.x.xxx.")[i % 2] if i >= 2 else "................")
    if i >= 8 and i < 16: arp(b, ("03423243", "0243.342", "03423243", "04323.43")[i % 4], 74 + h); k.comp("pad", b, "O_______________", v=48 + i, reg="ss", n=4, lo=57, hi=76)
    if i >= 12 and i < 16: k.bl("b2", b, ("r--r--..r-..R-..", "r--r--..r--.R-i-")[i % 2], 92, gate=.88); s.dr("dr", b, H="..x...x...x..xx.", v=.6)
for j, x in enumerate((9, 10, 11, 12, 13, 14, 15, 16)): me("wk", B + j * 2, x, KD, .72 + j * .015)
s.tidy("wk", B, B + 16)
# 群れが返事をして、わたしは、おくれて返事をする
for i, q, t, m, mq in ((1, 3.0, "F#5 A5 D6", "D5", 3.75), (3, 3.25, "E6 C#6 A5", "A4", 4.0), (6, 1.5, "B5 D6 F#6", "B4", 2.25), (8, 2.5, "D6 F#6 A6 F#6", "F#4", 3.5), (11, 3.5, "C#6 E6", "E4", 4.25), (13, 1.75, "A5 C#6 E6 A5", "C#5", 2.75), (15, .75, "G5 Bb5", "E4", 1.25)): run(b := B + i, q, t, 78); un((B + i) * 4 + mq, m, .7, 78)
b = B + 16; [k.cut(st, b * 4 + 3.5, (B + 18) * 4) for st in ("sub", "pc", "ky", "wk", "dr")]; un((B + 17) * 4 + .25, "A4", .9, 80); ch("pad", B + 16, "O_____________..", 62); s.add("wd", (B + 17) * 4 + 3.0, .8, n2m("A5"), 66)      # 「穴のように」の所だけ、伴奏に穴があく
for i in (18, 19): b = B + i; school(b * 4, b * 4 + (4 if i == 18 else 2.5), v=82, ctr=80, amp=8, per=4, ph=(i - 18) * np.pi, mask="xxxx.xxxxxx.xxxx"); k.bl("bs", b, "r--r--R-r--r-R--" if i == 18 else "r--r--R-........", 98); s.dr("kt", b, K="O.....O...O....." if i == 18 else "O.....O.........", S="........O......." if i == 18 else "........o.o.oooo", v=.92); ch("ss", b, "O__O__O_O__O____" if i == 18 else "O__O__O_........", 84, .85)
# ============ 3. まわれ（そろって動いて、そろって止まる） ============
B = AT["まわれ"]
for i in range(8):
    b = B + i; v = i * 2; last = i == 7
    if not last:
        ch("pop", b, ("O..O....O..O....", "O..O..O...O.O...", "O..O..O...O.O...", "O..O..O...O.O...", "O..O..O.........", "O..O..O...O.O...", "O...............")[i], 86 + v, .8); ch("cho", b, HOLD(b), 60 + v); i < 4 and subs(b, 88 + v); i < 4 and k.bl("bs", b, ("r--r----r--r----", "r-r-r-r-r-r-r-i-", "r-r-r-r-r-r-r-i-", "r-r-r-r-r-r-..i-", "", "", "")[i], 96 + v)
        dr("kt", b, K=("O..O....O..O....", "o...o...o...o...", "o...o...o...o...", "o...o...o...o.o.", "................", "................", "O...............")[i], S=("....O.......O...", "....o.......o...", "....o.......o...", "....o..-....o...", "................", "............o.oo", "O...............")[i], v=.88 + i * .02); s.dr("dr", b, H="x.x.x.x.x.xxx.xx" if i < 4 else "x...x...x...x..." if i == 4 else "x.x.x.x.x.x.x.x." if i == 5 else "................", v=.76); i in (4, 5) and s.dr("pc", b, SS=("....x.......x...", "....x..x....x.x.")[i - 4], v=.8)
        ch("ky", b, KP[i % 4], 74 + v, .9, 0, 3) if i < 6 else None; i >= 4 and i < 6 and ch("ss", b, HOLD(b), 74 + v)
        i in (1, 3) and run(b, 3.5, ("E6 C#6", "D6 B5")[i // 2], 80)
    else: ch("fc", b, "O_______O_______", 84); s.add("sub", b * 4, 2.8, k.rt("F#", 26), 86); s.dr("kt", b, K="o.......o.......", v=.8); ch("cho", b, "O___________....", 70)
un((B + 6) * 4 + 2.75, "F#4", 1.0, 84); k.quiet((B + 8) * 4 - 1.0, (B + 8) * 4, keep=())
# ============ 4. 黒い穴（サビ1・ロ長調。電子の音だけ） ============
B = AT["黒い穴"]; chorus(B, 12, lv=0, key=KB, src=(14, 13, 18, 15, 20, 17)); s.hit("kt", B * 4, "C1", 104); s.hit("kt", (B + 8) * 4, "C2", 96); b = B + 7; k.quiet(b * 4 + 2.0, b * 4 + 4, keep=("f1", "f2")); s.dr("dr", b, S="............x.oo", v=.8)
for i, t, q in ((1, "F#5 A#5 C#6", 2.75), (3, "E5 G5 A5 C#6 D#6", 2.5), (5, "E5 F#5 A5 C#6", 3.0), (7, "C#6 A#5 G#5 E5 D#5 C#5", 1.0), (9, "F#5 A#5 D#6", 2.75), (11, "G#5 B5 D#6 F#6 D#6", 2.75)): run(B + i, q, t)
for i, t in ((0, "G#4:2 A#4:1.5 C#5:.5"), (1, "A#4:1 F#4:1 G#4:1 C5:.5 G#4:.5"), (2, "G#4:1.5 B4:.5 B4:1 G4:1"), (3, "F#4:2 C#5:.5 B4:.5 G4:1"), (8, "G#5:1.5 F#5:.5 A#5:2"), (9, "F#5:1.5 A#5:.5 C6:1 G#5:1"), (10, "G#5:1.5 F#5:.5 B5:1.5 G5:.5"), (11, "F#5:2 G#5:1 B5:1")): s.mel("sl", B + i, t, v=82 if i < 8 else 86, metric=False)
for i, t in ((4, "D5:3 F#5:.5 A5:.5"), (5, "E5:3 C#5:.5 E5:.5"), (6, "G#5:2 A#5:1 F#5:1")): s.mel("gl", B + i, t, v=80, metric=False)
for i, t in ((1, ". . . . . . . . . . . . C#5 . F#5 ."), (3, ". . . . . . . . . . . . . E5 C#5 ."), (9, ". . . . . . . . . . . . C#5 . F#5 ."), (11, ". . . . . . . . . . . . G#4 B4 D#5 F#5")): s.six("chp", B + i, t, v=82, d=.24)
for i in range(12, 16):      # まわれ、まわれ、ついていくよ（1つずつ、音がへる）
    b = B + i; j = i - 12; ch("fc", b, ("O__O__O_O__O__O_", "O__O__O_O_______", "O_______O_______", "O_______________")[j], 88 - j * 3); ch("cho", b, HOLD(b), 64); k.bl("bs", b, ("r--r--R-r--r--R-", "r--r--R-r-------", "r-------r-------", "r---------------")[j], 98 - j * 2); subs(b, 90, False); j < 3 and hop(b, HP[(j + 3) % 6], 80 - j * 5); dr("kt", b, K=("O.....O...O.....", "O.....O.........", "O...............", "O...............")[j], S=("........O.......", "........O.......", "........O.......", "................")[j], v=.95 - j * .04); j < 2 and s.dr("dr", b, H="x.x.x.x.x.xxx.x.", v=.76); ch("ss", b, HOLD(b), 74 - j * 3) if j < 2 else None
un((B + 13) * 4 + 1.75, "F#4", .8, 82); un((B + 15) * 4 + 3.5, "C#5", .9, 82)
# ============ のこり ============
B = AT["のこり"]
for i in range(4):
    b = B + i; ch("pop", b, ("O..O..O.O..O....", "O..O..O...O.O...", "O..O..O.O..O....", "O_______........")[i], 90, .78); ch("fc", b, HOLD(b), 80); k.bl("bs", b, ("r--r--R-r--r--R-", "r--r--R-r--r-R--", "r--r--R-r--r--i-", "r-------........")[i], 98); subs(b, 90, i < 3); hop(b, HP[(i * 2 + 1) % 6], 88) if i < 3 else None; dr("kt", b, K=("O...O...O...O...", "O...O...O...O...", "O...O...O...O.O.", "O...............")[i], S=("....O.......O...", "....O..-....O...", "....O.......O..-", "................")[i], v=.95); i < 3 and s.dr("dr", b, H="x.x.x.xxx.x.x.xx", v=.8)
    s.six("chp", B + i, ("D5 . . D5 . . F#4 . B4 . . . A4 . . .", "E5 . . E5 . . A4 . C#5 . . . B4 . . .", "F#5 . . F#5 . . C#5 . D#5 . . . A#4 . . .", "F#5 . . . . . . . . . . . . . . .")[i], v=90, d=.34)
s.hit("kt", B * 4, "C2", 92); un((B + 3) * 4 + 2.5, "G#4", .9, 84)
# ============ 5. すりぬけた（足だけの4つ打ち。水の中のように、やわらかい） ============
B = AT["すりぬけた"]
for i in range(16):
    b = B + i; g = i in (7, 8); h = i // 4; ch("ky", b, KP[(2, 3, 2, 1)[i % 4]], 74 + h * 2, .9, 0, 3); subs(b, 86, False); ch("dp", b, HOLD(b), 58 + h * 2, .9, -12) if not g else None
    if not g: dr("hk", b, K="o...o...o...o...", H=("..x...x...x...x.", "..x..xx...x...x.")[i % 2] if i >= 2 else "................", v=.82 + h * .03); dr("pc", b, SS=("....x..x....x...", "....x.....x.x...")[i % 2], v=.74); k.bl("b2", b, ("..r-..r-..r-..R-", "..r-..r-..r-r-i-")[i % 2], 90 + h * 2, gate=.86)
    if i >= 4 and not g: ch("pop", b, ("..O...O...O...O.", "..O..O....O..O..")[i % 2], 74 + h * 2, .7)
    if i in (2, 5, 11): run(b, (3.25, 1.5, 1.0)[(2, 5, 11).index(i)], ("G#5 B5 E6", "C#6 E6", "E6 C#6 A5")[(2, 5, 11).index(i)], 78); un(b * 4 + (4.0, 2.25, 2.0)[(2, 5, 11).index(i)], ("E4", "A4", "A4")[(2, 5, 11).index(i)], .7, 78)
for j, x in enumerate((23, 2, 5, 6)): me("wk", B + j * 2 + (0 if j < 3 else 3), x, KE, .7)
s.tidy("wk", B, B + 14)
b = B + 8; [(un(b * 4 + 1.5 + j * .5, x, .48, 86), s.add("f1", b * 4 + 1.5 + j * .5, .6, n2m(y), 88)) for j, (x, y) in enumerate(zip(("G#4", "B4", "E5", "G#5", "B5"), ("B5", "G#5", "E5", "B4", "G#4")))]      # 2本の線が、同じ所を通って、すりぬける
for i in (14, 15): b = B + i; ch("ss", b, HOLD(b), 76 + (i - 14) * 10); s.dr("kt", b, K="o...o...o...o..." if i == 14 else "o.o.o.o.o.......", S="....o.......o..." if i == 14 else "o...o...o.o.oooo", v=.86); ch("cho", b, HOLD(b), 72)
k.quiet(FIN("すりぬけた") - .5, FIN("すりぬけた"), keep=())
# ============ 6. 一糸みだれず（同じ形の和音が、平行に動く。向きを変える間が、2小節 → 1小節 → 半小節と、短くなる。1匹だけ、毎回おくれる） ============
B = AT["一糸みだれず"]; PW = {"Abmaj9": "G3 C4 Eb4 G4 Bb4", "Bmaj9": "A#3 D#4 F#4 A#4 C#5", "Dmaj9": "C#4 F#4 A4 C#5 E5", "Fmaj9": "E4 A4 C5 E5 G5"}; LT = {"Abmaj9": "Eb5", "Bmaj9": "F#5", "Dmaj9": "A4", "Fmaj9": "C5"}
P1, P2 = "O..O..O...O.O...", "O..O..O.O......."
def wall(b, c, pat, v=100): PS = PW[c].split(); s.comp("pop", b, PS, pat, v=v, gate=.8); s.comp("ss", b, PS, re.sub(r"O\.\.(?=O|\.)", "O_.", pat), v=v - 8, gate=.9); s.comp("s2", b, [x for x in PS[1:]], pat, v=v - 18, gate=.75, tr=12) if c != "Fmaj9" else None
for i in range(14):
    b = B + i; cs_ = k.cs(b); turn = i % 2 == 1 if i < 8 else True
    for x, c in enumerate(cs_): wall(b, c, (P1 if not turn else P2) if len(cs_) == 1 else ("O..O..O." + "........", "........" + "O..O..O.")[x], 100 + (i >= 8) * 4)
    s.comp("fc", b, PW[cs_[0]].split(), "O_______________" if not turn else "O_________......" if len(cs_) == 1 else "O_______........", v=84); len(cs_) > 1 and s.comp("fc", b, PW[cs_[1]].split(), "........O_______", v=84)
    dr("kt", b, K="O...O...O...O..." if not turn or i >= 12 else "O...O...O.......", S="....O.......O..." if not turn or i >= 12 else "....O...........", v=1.0); s.dr("dr", b, H="x.x.x.x.x.xxx.xx" if not turn else "x.x.x.x.x.......", S="....O.......O..." if not turn else "....O...........", v=.84); s.dr("pc", b, SS="...x..x..x....x.", v=.66)
    for x, c in enumerate(cs_):
        r = k.rt(c, 28); L = 16 // len(cs_); seq = ([0, None, None, 0, None, 12, 0, None, None, 12, 0, None, 7, None, 12, None] if not turn else [0, None, None, 0, None, 12, 0, None, 0] + [None] * 7)[:L]; [s.add("bs", b * 4 + x * 4 / len(cs_) + j * .25, .24, r + q, 104) for j, q in enumerate(seq) if q is not None]; s.add("sub", b * 4 + x * 4 / len(cs_), (3.6 if not turn else 2.4) / len(cs_), k.rt(c, 26), 94)
        T_ = sorted(n2m(y) for y in PW[c].split()); OP = ([None, (1, 0), (1, 1), None, (2, 0), None, (2, 1), (3, 0), None, (3, 1), None, (1, 1), None, (2, 1), (4, 0), None] if not turn else [(2, 0), None, (2, 1), None, (3, 0), (3, 1), None, (4, 0)] + [None] * 8)[:L]; [s.add("oj", b * 4 + x * 4 / len(cs_) + j * .25, .2, T_[q[0]] + 12 * q[1], 96 if T_[q[0]] + 12 * q[1] >= 79 else 78) for j, q in enumerate(OP) if q is not None]
    if turn: un(b * 4 + (3.0 if len(cs_) == 1 else 3.5), LT[cs_[-1]], .8, 92)
CHD = (("G4 . . Bb4 . . C5 . . . Eb5 . C5 . . .", "Bb4 . . C5 . . G4 . . . . . . . . ."), ("Eb5 . . C5 . . Bb4 . . . G4 . Bb4 . . .", "C5 . . Eb5 . . G5 . . . . . . . . ."))
for i in range(8): s.six("chp", B + i, CHD[(i // 2) % 2][i % 2], v=88, tr=(0, 3, 6, 9)[i // 2] - (12 if i >= 6 else 0), d=.4)
for i in range(8, 12): s.six("chp", B + i, "Bb4 . . C5 . . Eb5 . . . . . . . . .", v=90, tr=(0, 3, -6, -3)[i - 8], d=.4)
[s.hit("kt", (B + i) * 4, x, v) for i, x, v in ((0, "C1", 112), (4, "C2", 96), (8, "C1", 104), (12, "C2", 100), (14, "C1", 108))]; s.dr("kt", B + 7, T3="............o.o.", T4=".............o.o", v=.85)
b = B + 14; wall(b, "Abmaj9", "O...............", 112); s.hit("kt", b * 4, "K", 118); s.hit("kt", b * 4, "S", 108); s.add("sub", b * 4, 3.0, 32, 96); school(b * 4 + 1, b * 4 + 4.5, v=76, ctr=86, amp=8, per=6, ph=1.4, mask="xxxxxxxxxx.x.x.x"); un((B + 15) * 4 + 1.0, "Eb5", 1.2, 88)
# ============ 7. 消灯（青が消え、赤が消え、千の光が、いちどに） ============
B = AT["消灯"]
for i in range(10):
    b = B + i; c = k.ch(b); ch("pad", b, HOLD(b), 66); i < 8 and subs(b, 86, False)
    if i < 7: ch("ky", b, KP[i % 4], 80, .9, 0, 3)                                                                                          # 赤い光
    if i < 5: school(b * 4 + (0 if i == 3 else 2.5 if i != 2 else 1.5), b * 4 + (4 if i < 4 else 3.0), v=78, per=4, ph=i, ctr=80, mask="xx.xxx.xx.xxxxxx", st=("f1", "f2", "f1", "f2"))        # 青い光
    if i < 6: dr("pc", b, v=.88, K="o.....o...o.....", S="........o......." if i < 4 else "................", H="x.x.x.xxx.x.x.x." if i < 3 else "x...x...x...x..." if i < 5 else "................")
    if i < 4: k.bl("b2", b, "r--r--..r-..R-..", 90)
k.cut("ky", (B + 6) * 4 + 3.5, (B + 8) * 4); [s.add("ky", (B + 6) * 4 + 3.5 + j * .25, .5, n2m(p), 74 - j * 8) for j, p in enumerate(("Eb5", "C5", "Ab4", "F4"))]; [s.add(("f1", "f2")[j % 2], (B + 4) * 4 + 3.5 + j * .25, .6, n2m(p), 84 - j * 7) for j, p in enumerate(("C6", "Ab5", "F5", "Db5", "C5"))]
for i in (8, 9): b = B + i; ch("cho", b, HOLD(b), 72); ch("fc", b, HOLD(b), 78 + (i - 8) * 6); s.dr("pc", b, K="o.......o.......", v=.9); subs(b, 88, False)
q = (B + 10) * 4; big("ts", B + 10, 0, 3.8, "Db3 Ab3 Db4 Eb4 F4 Bb4", 94); un((B + 11) * 4 + 1.5, "Eb5", 1.8, 88); s.add("wd", (B + 11) * 4 + .25, .8, n2m("Ab5"), 74)
# ============ 8. 暗い水（電子の音は、もう無い。心臓・しずく・ピアネット・指弾きのベース） ============
B = AT["暗い水"]; UP = ("O_____..O_______", "..O___O_....O___", "O_____..O_____O_", "..O_____O_______")
for i in range(12):
    b = B + i; k.comp("un", b, UP[i % 4], v=66 + i, n=3, lo=54, hi=69, gate=.98); [s.add("hb", b * 4 + t, .9, 36, 82 + i) for t in (0, 2)] if i >= 3 else None
    if i >= 6: k.bl("rb", b, ("r-----..5---R---", "r-----..r---i---")[i % 2] if i < 11 else "r---------------", 80 + i)
    if i in (1, 5, 8, 10): s.add("pno", b * 4, 3.8, k.rt(k.ch(b), 33), 62); s.add("pno", b * 4 + .02, 3.8, k.rt(k.ch(b), 33) + 12, 54)
for t, p in ((0, 1.0), (2, 3.0), (3, 1.5), (6, .5), (7, 2.75), (9, 3.5), (11, 2.0)): s.add("wd", (B + t) * 4 + p, .8, k.voice(k.at((B + t) * 4 + p), "wd", 76, 90, 2)[0], 66)
# ============ 9. 灯り（生の音が、1つずつ入る） ============
B = AT["灯り"]
for i in range(6):
    b = B + i; c = k.ch(b); k.comp("un", b, UP[i % 4], v=68 + i * 2, n=3, lo=54, hi=69, gate=.98); [s.add("hb", b * 4 + t, .9, 36, 88 - i * 3) for t in (0, 2)]; s.add("pno", b * 4, 3.8, k.rt(c, 28), 62 + i * 3); k.bl("rb", b, "r-----r-R---5---" if i % 2 == 0 else "r-----..5---i---", 84 + i * 2)
    i >= 2 and s.s1("pno", b, 23 if i % 2 == 0 else 2, [Q7(c)], KB, "R", .62, 0, 56, 76); i >= 3 and arp(b, ("", "", "", "0342.342", "03423243", "04323432")[i], 70 + i * 3); i >= 4 and s.dr("kt", b, K="o.......o.......", SS="....x.......x...", v=.6 + (i - 4) * .1)
[s.add("pno", (B + 6) * 4, 3.6, n2m(p), v) for p, v in (("E2", 84), ("B3", 74), ("D#4", 72), ("F#4", 76), ("G#4", 74))]; s.add("wd", (B + 6) * 4 + 2.5, .8, n2m("F#6"), 66); s.dr("kt", B + 7, T3="........o.o.....", T4="............oo..", v=.86); s.dr("dr", B + 7, S="..........x.x.oo", v=.7); run(B + 7, 1.5, "F#5 A5 D6 E6 F#6", 82)
# ============ 10. 青い線（ニ長調。生の音と、もどってきた光） ============
B = AT["青い線"]; chorus(B, 12, lv=1, real=True); s.hit("kt", B * 4, "C1", 112); s.hit("kt", (B + 4) * 4, "C2", 96); s.hit("kt", (B + 8) * 4, "C1", 106); b = B + 7; k.quiet(b * 4 + 2.0, b * 4 + 4, keep=("f1", "f2")); s.dr("dr", b, S="............x.oo", v=.8)
FLD = ((1, "A5 C#6 E6", 2.75), (3, "G5 Bb5 C6 E6 F#6", 2.5), (5, "G5 A5 C6 E6", 3.0), (7, "E6 C#6 B5 G5 F#5 E5", 1.0), (9, "A5 C#6 F#6", 2.75), (11, "B5 D6 F#6 A6 F#6", 2.75))
[run(B + i, q, t) for i, t, q in FLD]
for i, t in ((0, "B4:2 C#5:1.5 E5:.5"), (1, "C#5:1 A4:1 B4:1 D#5:.5 B4:.5"), (2, "B4:1.5 D5:.5 D5:1 Bb4:1"), (3, "A4:2 E5:.5 D5:.5 Bb4:1"), (8, "B5:1.5 A5:.5 C#6:2"), (9, "A5:1.5 C#6:.5 D#6:1 B5:1"), (10, "B5:1.5 A5:.5 D6:1.5 Bb5:.5"), (11, "A5:2 B5:1 D6:1")): s.mel("sl", B + i, t, v=84 if i < 8 else 88, metric=False)
for i, t in ((4, "F5:3 A5:.5 C6:.5"), (5, "G5:3 E5:.5 G5:.5"), (6, "B5:2 C#6:1 A5:1")): s.mel("gl", B + i, t, v=82, metric=False)
CPD = ((1, ". . . . . . . . . . . . E5 . A5 ."), (3, ". . . . . . . . . . . . . G5 E5 ."), (5, "G5 . . E5 . . G5 . . . . . . . . ."), (9, ". . . . . . . . . . . . E5 . A5 ."), (11, ". . . . . . . . . . . . B4 D5 F#5 A5")); [s.six("chp", B + i, t, v=84, d=.24) for i, t in CPD]
for i in range(12, 16):      # わたしは ここに いるよ（ドラムが半分に広がって、ピアノとアコギが前に出る）
    b = B + i; j = i - 12; aco(b, ("D...d.dud...D.du", "D.d.d.dud.d.D.du", "D...d.dud.d.D.du", "D.d.d.d.D.D.D.D.")[j], 84); ch("pno", b, ("O_____O_O___O___", "O___O_O_O_O_O___", "O_____O_O_O_O_O_", "O_O_O_O_O_O_O_O_")[j], 92); s.add("pno", b * 4, 3.6, k.rt(k.ch(b), 28), 94); s.add("pno", b * 4, 3.6, k.rt(k.ch(b), 28) + 12, 86); ch("ss", b, HOLD(b), 88); ch("fc", b, HOLD(b), 84); ch("cho", b, HOLD(b), 74); k.bl("rb", b, ("r-----r-r---5-i-", "r-----r-r-R-5-i-", "r---r-R-r---5---", "r-r-r-r-r-r-r-r-")[j], 102); subs(b, 92, j == 3)
    dr("kt", b, K=("O.....O...O.....", "O.....O.O.O.....", "O.....O...O.O...", "O...O...O...O...")[j], S=("........O.......", "........O..-....", "........O.......", "O...O...O.O.OOOO")[j], RD="x...x...x...x..." if j < 3 else "................", C1="O..............." if j == 0 else "................", v=1.0); s.dr("dr", b, H="x.x.x.x.x.xxx.x." if j < 3 else "................", v=.7); j in (1, 2) and hop(b, HP[j + 3], 78)
s.mel("gl", B + 12, "D5:1 r:2 F#5:1", v=82, metric=False); s.mel("gl", B + 14, "r:2 A5:.5 B5:.5 D6:1", v=86, metric=False)
# ============ あと（全員でフックを弾く） ============
B = AT["あと"]; chorus(B, 3, lv=2, real=True, src=(16,), off=1, hook=True); s.hit("kt", B * 4, "C1", 116); s.hit("kt", B * 4, "C2", 98)
for i, t in enumerate(("F#5 . . . F#5 . A4 . E5 . . . E5 . D5 .", "D5 . C#5 . B4 . . . A4 . A4 . . . A4 .", "F#5 . . . F#5 . A4 . E5 . . . E5 . D5 .", "D5 . E5 . F#5 . . . . . . . . . . .")): s.six("chp", B + i, t, v=94, d=.34); s.six("gl", B + i, t, v=80, d=.36)
b = B + 3; ch("ss", b, "O__O__O_O.......", 100, .85); ch("s2", b, "O__O__O_O.......", 86, .8, 12); ch("pno", b, "O__O__O_O_______", 96); aco(b, "D.d.D.d.D.......", 88); k.bl("rb", b, "r--r--r-r-------", 104); k.bl("bs", b, "r--r--r-r-......", 100); subs(b, 92); s.dr("kt", b, K="O..O..O.O.......", S="........O...o.oo", v=1.0); run(b, 2.5, "A5 E5 D5 A4", 78); k.quiet(b * 4 + 3.5, b * 4 + 4, keep=())
# ============ 11. 最後 ============
B = AT["最後"]; chorus(B, 12, lv=2, real=True, src=(18, 15, 20, 13, 17, 16), off=1); s.hit("kt", B * 4, "C1", 114); s.hit("kt", (B + 8) * 4, "C1", 108); s.hit("kt", (B + 8) * 4, "C2", 96)
for st in s.P:      # 「くらい よるを およいだ ことも」は、ピアノとアコギと歌だけ（音の種類をへらす）
    if st not in ("pno", "ag", "mel", "wk"): k.cut(st, (B + 4) * 4, (B + 6) * 4)
for i in (4, 5): b = B + i; subs(b, 84, False); ch("cho", b, HOLD(b), 66); s.dr("kt", b, K="o.......o......." if i == 4 else "o...o...o.o.o.o.", S="................" if i == 4 else "........o.o.oooo", v=.8)
for i, t in ((0, "B5:1 A5:1 C#6:1.5 B5:.5"), (1, "A5:1 C#6:1 B5:1 D#6:.5 B5:.5"), (2, "B5:1 G5:.5 A5:.5 D6:1 Bb5:1"), (3, "A5:1 D6:1 C6:.5 Bb5:.5 E5:1"), (8, "D6:1.5 B5:.5 C#6:1 E6:1"), (9, "B5:1 D6:1 Bb5:1 G5:1"), (10, "A5:1 D6:1 D#6:1 C6:1"), (11, "B5:1 D6:1 C#6:1 E6:1")): s.mel("sl", B + i, t, v=88, metric=False)
for i, t in ((6, "B5:1 C#6:1 B5:1 A5:1"), (7, "G#5:1 B5:1 C#6:2")): s.mel("gl", B + i, t, v=86, metric=False)
[run(B + i, q, t, 90) for i, t, q in ((1, "E6 C#6 A5", 2.75), (3, "F#6 E6 C6 Bb5 G5", 2.5), (7, "E5 G5 B5 C#6 E6 G6", 2.0), (9, "G5 Bb5 D6", 2.75), (11, "C#6 E6 G6 F#6", 2.75))]; [s.six("chp", B + i, t, v=86, d=.24) for i, t in CPD if i != 5]
for j in range(4):      # わたしが先・群れがあと
    b = B + 12 + j; c = k.ch(b); pt = "O_____O_O_______" if j < 3 else "O_____O_O___...."; ch("ss", b, pt, 102, .97); ch("s2", b, pt, 88, .96, 12); ch("fc", b, "O_______________" if j < 3 else "O___________....", 92); ch("cho", b, "O_______________" if j < 3 else "O___________....", 78); ch("pno", b, pt, 98); [s.add("pno", b * 4 + t, d, k.rt(c, 28) + o, 100 - o) for t, d in ((0, 1.4), (1.5, .5), (2, 1.9)) for o in (0, 12)]
    k.bl("bs", b, ("r-----R-r---r---", "r-----R-r---r---", "r-----R-r-r-r-r-", "r-----R-r---....")[j], 108); k.bl("rb", b, ("r-----R-r---r---", "r-----R-r---r---", "r-----R-r-r-r-r-", "r-----R-r---....")[j], 104); s.add("sub", b * 4, 1.9, k.rt(c, 26), 96); s.add("sub", b * 4 + 2, 1.8 if j < 3 else .9, k.rt(c, 26), 94)
    dr("kt", b, K=("O.....O...O.....", "O.....O.O.O.....", "O.....O.O.O.O...", "O...O...O.O.....")[j], S=("........O.......", "....O.......O...", "O...O...O...O...", "O.O.O.O.OOOO....")[j], v=1.0); s.dr("dr", b, S=("........O.......", "....O.......O...", "O...O...O...O...", "O.O.O.O.OOOO....")[j], v=.78); s.hit("kt", b * 4, ("C1", "C2", "C1", "C2")[j], 104)
    T = sorted(k.voice(c, "sq", 69, 90, 4)); [s.add(("f1", "f2", "sq")[x % 3], b * 4 + 1.0 + x * .25, .4, T[y], 74 + x + j * 3) for x, y in enumerate(([0, 2, 1, 3, 2, 0, 3, 1] * 2)[:12 if j < 3 else 8])]
    s.mel("gl", b, ("A5:.5 r:.5 A4:.5 r:2.5", "C6:.5 r:.5 C5:.5 r:2.5", "Eb6:.5 r:.5 Eb5:.5 r:2.5", "F#6:.5 r:.5 F#5:.5 r:2.5")[j], v=92, metric=False)
k.quiet(FIN("最後") - 1.0, FIN("最後"), keep=("f1", "f2", "sq"))
# ============ ついてくる ============
B = AT["ついてくる"]; chorus(B, 3, lv=2, real=True, src=(13,), off=2, hook=True); s.hit("kt", B * 4, "C1", 118); s.hit("kt", B * 4, "C2", 104)
for i, t in enumerate(("F#5 . . . F#5 . A4 . E5 . . . E5 . D5 .", "D5 . C#5 . B4 . . . A4 . A4 . . . A4 .", "F5 . . . F5 . A4 . E5 . . . E5 . D5 .")): s.six("un", B + i, t, v=100, d=.4); s.six("chp", B + i, " ".join((". . " + t).split()[:16]), v=84, d=.34)      # わたし（ピアネット）が先、群れが半拍あと
b = B + 3; [s.hit("kt", b * 4, x, v) for x, v in (("K", 118), ("C1", 112), ("S", 106))]; s.add("sub", b * 4, 3.6, 26, 94); s.add("rb", b * 4, 3.6, 38, 106); [s.add("pno", b * 4, 5.6, n2m(p), 98) for p in ("D2", "D3", "A3", "D4", "E4", "F#4", "A4", "D5")]; ch("ss", b, "O_______________", 96); ch("fc", b, "O_______________", 90); ag.strum(b * 4, 3.9, "x-0-0-2-3-0", "D", 102, .016); un(b * 4 + .5, "D5", 1.0, 92); run(b, 1.0, "D6 A5 F#5 D5", 78)
# ============ 12. ふれた ============
B = AT["ふれた"]
for i in range(8):
    b = B + i; c = k.ch(b); cr = i == 6; not cr and k.comp("un", b, UP[i % 4], v=70, n=3, lo=54, hi=69, gate=.98); s.add("pno", b * 4, 3.9, k.rt(c, 33), 68); s.add("hb", b * 4, .9, 36, 74 - i * 2); s.add("hb", b * 4 + 2, .9, 36, 70 - i * 2); not cr and arp(b, ("03423243", "0243.342", "0342.423", "04323.43", "03423243", "0243.342", "", "0342....")[i], 74 - i); i < 6 and k.bl("rb", b, "r-----r-R---5---" if i % 2 == 0 else "r-----..5---i---", 82 - i)
b = B + 6; [un(b * 4 + t, p, .6, 82) for t, p in ((0, "F#4"), (.75, "A4"), (1.5, "D5"), (2.25, "F#5"), (3.0, "D5"))]; [un(b * 4 + t, p, .6, 76, "un2") for t, p in ((.375, "F#5"), (1.125, "D5"), (1.875, "A4"), (2.625, "F#4"), (3.375, "A4"))]
q = (B + 8) * 4; [s.add("pno", q, 6.8, n2m(p), v) for p, v in (("D2", 70), ("A3", 60), ("E4", 58), ("F#4", 62))]; un(q + 3.0, "A4", 3.6, 88); un(q + 3.0, "A4", 3.6, 86, "un2"); s.add("wd", q + 4.5, .8, n2m("A5"), 58)      # 2匹が、同じ音で止まる
# ============ 調声 ============
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); K = KIND.get(n, "verse"); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]; mk = ""
    if K == "chorus" or n == "まわれ":
        if L >= .95 or x["head"]: mk += "!"
        if up and x["midi"] >= x["prev"] + 7: mk += "/"
        return mk + ("~" if L >= 1.4 else "")
    if K in ("bridge", "outro"): return ("?" if L <= .5 and not x["head"] else "") + ("/" if up and x["midi"] >= x["prev"] + 4 and L >= .9 else "") + ("~" if L >= 1.4 else "")
    return ("!" if x["head"] else "?" if L <= .5 and q % 1 > .01 else "") + ("/" if up and x["midi"] >= x["prev"] + 5 and L >= .9 else "") + ("~" if L >= 1.4 else "")
VX = k.vox(); VX.N["voc"] = NOTES; PCS = lambda b, d=0: [x for x in pcs(k.at(b)) if not (k.at(b).endswith(("9", "maj7")) and x == split_(k.at(b))[0] and d >= 1)] or pcs(k.at(b)); UPT = ((3, 0), (4, 0), (5, .8), (7, 2), (8, 1.2), (9, 1.2))
CN = [e for e in NOTES if k.where(e[0] + .6)[0] in ("黒い穴", "青い線", "最後", "ついてくる")]; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN
VX.N["voc2"] = sorted(VX.under(NOTES, PCS, *z("まわれ", 0, 7)) + VX.under(NOTES, PCS, AT["黒い穴"] * 4 - .6, FIN("黒い穴")) + VX.under(NOTES, PCS, AT["青い線"] * 4 - .6, FIN("青い線")) + VX.under(NOTES, PCS, AT["最後"] * 4 - .6, FIN("最後")))
VX.N["voc3"] = sorted(VX.under(NOTES, PCS, *z("青い線", 4, 7), up=True, table=UPT) + VX.under(NOTES, PCS, *z("青い線", 12, 16), up=True, table=UPT) + VX.under(NOTES, PCS, (AT["最後"] + 8) * 4 - .6, FIN("最後"), up=True, table=UPT))
_t = (AT["最後"] + 12) * 4
for st in ("voc2", "voc3"): VX.N[st] = [(b, min(d, 4 - (b + 1e-6) % 4) if b >= _t else d, p, w) for b, d, p, w in VX.N[st]]      # 和音が変わる所で、ハモリだけ先に終わる
VX.N["voc2"] = [(b, min(d, FIN("黒い穴") - b) if b < FIN("黒い穴") else d, p, w) for b, d, p, w in VX.N["voc2"]]; VX.N["voc2"].append((FIN("最後"), 4.0, n2m("D5"), "あ")); VX.N["voc3"].append((FIN("最後"), 4.0, n2m("A5"), "あ"))
ECO = [("F#4", "A4"), ("A4", "C5"), ("C5", "Eb5"), ("D#5", "F#5")]; VX.N["eco"] = [(_t + i * 4 + 3.0 + t, d, n2m(p), w) for i in range(4) for (t, d, w), p in zip(((0, .25, "ま"), (.25, .25, "わ"), (.5, .5, "れ")), (ECO[i][0], ECO[i][0], ECO[i][1]))]      # 群れの声
VCH.sort(); VX.N["vch"] = VCH; VX.N["vch2"] = VX.under(VCH, PCS, 0, k.BARS * 4)
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({"ガラスの海": (-.12, .02), "まわれ": (0, .14), "黒い穴": (.12, .2), "すりぬけた": (-.14, 0), "消灯": (-.06, -.02), "暗い水": (-.3, -.12), "灯り": (-.22, .02), "青い線": (.18, .28), "最後": (.22, .34), "ついてくる": (.3, .2), "ふれた": (-.26, -.18)})
    if W("voc"): VX.sing("voc", NOTES, "cute", tune, {"verse": 7, "chorus": 15, "pre": 9, "bridge": 13, "outro": 14}, DY, more=dict(human=.18))
    if W("dbl1"): VX.sing("dbl1", CN, "cute", tune, {"chorus": 10}, [], human=.42, more=SV_(.2, .985))
    if W("dbl2"): VX.sing("dbl2", CN, "cute", tune, {"chorus": 10}, [], human=.42, more=SV_(.2, 1.02))
    if W("voc2"): VX.sing("voc2", VX.N["voc2"], "cute", lambda x: "", {"chorus": 9, "pre": 6}, [], human=.3, more=SV_(.45, .97))
    if W("voc3"): VX.sing("voc3", VX.N["voc3"], "cute", lambda x: "", {"chorus": 9}, [], human=.35, more=SV_(.5, 1.05))
    if W("vch"): VX.chops("vch", VCH, .34, voice="cute", tune=lambda x: "!" if x["head"] else "", dyn=[], human=.1, more=dict(SV_(.0, 1.08, 1.0), human=.1)); VX.chops("vch2", VX.N["vch2"], .34, voice="cute", tune=lambda x: "", dyn=[], human=.2, more=SV_(.2, 1.12, 1.0))
    if W("eco"): VX.sing("eco", VX.N["eco"], "cute", lambda x: "", {}, [], human=.4, more=SV_(.6, 1.08, 1.4))
k.melodize(NOTES)
# ============ 混ぜる ============
LOUD = {"千匹": -14.8, "泳ぎだす": -12.2, "ガラスの海": -14.8, "まわれ": -15.8, "黒い穴": -11.9, "のこり": -12.0, "すりぬけた": -14.4, "一糸みだれず": -11.8, "消灯": -14.6, "暗い水": -17, "灯り": -15.8, "青い線": -11.5, "あと": -11.4, "最後": -11.2, "ついてくる": -11.2, "ふれた": -17}
KTGT = [-5, -1, -2, -2.5, -3, -4.5, -6.5, -9.5, -14]; TOP = 0.0; MONO = 130; KICKS = ("kt", "hk"); BASSES = ("bs", "b2", "rb", "sub"); LEADS = {"*": ["sl"], "千匹": ["un"], "泳ぎだす": ["chp"], "のこり": ["chp"], "一糸みだれず": ["chp"], "あと": ["chp"]}; SKIP = ("mel", "ts", "f1", "f2", "bell", "wd", "hb"); FADE = 2.5; RAMP = .02; LUFS = -12.6; DESC = "仮（重音テトの Kawaii future bass。光る魚の群れの中の、光らない1匹）"
def cfg(vocal=True):
    d, H = D_, H_; BR = lambda g: {n: [("hs", 3200, g)] for n in ("泳ぎだす", "のこり", "一糸みだれず", "あと", "ついてくる")}; DK = lambda g: {n: [("hs", 2400, g)] for n in ("ガラスの海", "すりぬけた", "消灯")}; vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    C = {"kt": d(lv=-17.2, tr=(3, -1.5), peak=17, rm=-26, pl=-30), "dr": d(lv=-21, tr=(4, -2), rm=-30, pl=-30), "pc": d(lv=-24, tr=(3, -1), rm=-26, pl=-26, w=1.1, au={"ガラスの海": 5, "すりぬけた": 3, "消灯": 5}), "hk": d(lv=-19, tr=(3, -1), rm=-30, pl=-34), "sub": d(lv=-21.5, eq=[H(25), ("lpf", 900)], duck=2), "bs": d(lv=-20.5, eq=[H(60), ("pk", 260, -1.5, 1)], w=.7, lo=150, duck=2, au={"青い線": -3, "最後": -2.5, "あと": -1, "ついてくる": -1.5, "泳ぎだす": 1, "のこり": 1, "一糸みだれず": 1}), "b2": d(lv=-20, eq=[H(50), ("pk", 260, -1.5, 1)], w=.5, lo=150, duck=3), "rb": d(lv=-20, eq=[H(40), ("pk", 230, -1.5, 1), ("pk", 850, 2, .8)], comp=(3, 2.2, 16, 140), peak=14, duck=1.5, rm=-26, au={"暗い水": 1, "ふれた": 1}),
        "ss": d(lv=-22, eqs=BR(3), au={"千匹": 2, "泳ぎだす": -2.5, "ついてくる": -3}, eq=[H(190), ("pk", 400, -2, 1), ("hs", 7500, -4)], w=1.12, duck=2.5, rm=-28, pl=-22, hl=-27, **vk(2300, 4)), "s2": d(lv=-28, eqs=BR(2), au={"千匹": 2, "あと": -3, "泳ぎだす": -3, "のこり": -3, "一糸みだれず": -2, "ついてくる": -3}, eq=[H(420), ("hs", 7500, -4)], w=1.2, duck=2.5, pl=-20, hl=-24, **vk(2600, 4)), "fc": d(lv=-24.5, eqs=BR(3), au={"千匹": 2, "泳ぎだす": -4, "ついてくる": -3, "一糸みだれず": 1, "のこり": 1}, eq=[H(170), ("pk", 330, -2, 1), ("hs", 7500, -4)], w=1.05, duck=2, pl=-20, hl=-25, **vk(2300, 3.5)), "pop": d(lv=-25, eqs=BR(4), au={"まわれ": 2.5, "泳ぎだす": 4.5, "千匹": 2, "のこり": 3.5, "一糸みだれず": 3.5, "すりぬけた": 2}, eq=[H(210), ("hs", 7500, -3)], w=1.1, duck=2, pl=-20, hl=-25, **vk(2500, 3)), "cho": d(lv=-28, au={"あと": 3, "泳ぎだす": 3, "千匹": 2.5, "のこり": 3, "一糸みだれず": 3, "ついてくる": 2.5}, eq=[H(220), ("pk", 2500, -2, .8), ("hs", 7000, -3)], w=1.15, duck=2, hl=-19, **vk(2000, 3)), "pad": d(lv=-25.5, eq=[H(220)], w=1.25, duck=3, hl=-18, **vk(1800, 2)), "dp": d(lv=-25, eq=[H(110), ("pk", 260, -1.5, 1)], w=1.15, duck=2.5, hl=-19, **vk(1600, 2)),
        "wk": d(lv=-25.5, eqs=DK(-2), au={"ガラスの海": 3, "すりぬけた": 3, "泳ぎだす": 3, "のこり": 3}, eq=[H(170), ("pk", 330, -1.5, 1)], w=1.0, pan=-.3, duck=2, pl=-21, hl=-25, **vk(2300, 3)), "ky": d(lv=-22, eqs=DK(-3), eq=[H(150), ("pk", 330, -2, 1), ("hs", 8000, -1.5)], w=1.1, pan=.15, duck=2, pl=-20, hl=-25, **vk(2300, 3)), "pno": d(lv=-23.5, eq=[H(50), ("pk", 300, -2, 1), ("pk", 3200, 1, 1)], comp=(4, 2, 14, 140), w=.95, duck=1.5, rm=-24, pl=-23, hl=-26, au={"灯り": 0, "ふれた": 0, "暗い水": -2, "あと": 4, "ついてくる": 3}, **vk(2100, 3)),
        "oj": d(lv=-22, eq=[H(230), ("pk", 3300, -1.5, 1), ("hs", 8500, -2)], w=1.0, pan=.28, duck=2, pl=-19, hl=-24, au={"あと": 2, "一糸みだれず": 3, "泳ぎだす": 1.5, "のこり": 2}, **vk(2600, 3)), "f1": d(lv=-24, eq=[H(330), ("hs", 9000, -2)], w=.5, pan=-.75, duck=1, pl=-15, hl=-18, au={"泳ぎだす": 0, "千匹": 2}), "f2": d(lv=-24, eq=[H(330), ("hs", 9000, -2)], w=.5, pan=.75, duck=1, pl=-15, hl=-18, au={"泳ぎだす": 0, "千匹": 2}), "sq": d(lv=-25.5, eq=[H(330)], w=1.1, pl=-17, hl=-19), "bell": d(lv=-28, eq=[H(400)], w=1.1, pl=-15, hl=-16), "chp": d(lv=-22, eq=[H(230), ("hs", 9000, -1)], w=.9, pan=-.15, duck=1.5, pl=-17, hl=-21, au={"あと": 3, "泳ぎだす": 3, "一糸みだれず": 2.5, "のこり": 2.5}),
        "vch": d(lv=-21, au={"泳ぎだす": -1.5, "ついてくる": -4}, eq=[H(260), ("pk", 420, -2, 1), ("pk", 2800, 2, .9), ("hs", 7000, 3)], comp=(-2, 3, 4, 60), w=1.0, duck=1, pl=-17, hl=-21), "vch2": d(lv=-28.5, eq=[H(300), ("hs", 7000, 2)], w=1.0, pan=.3, duck=1, pl=-16, hl=-20), "sl": d(lv=-24.5, eq=[H(200), ("pk", 2800, -1.5, 1)], pan=-.2, w=.9, duck=1.5, pl=-18, hl=-20, **vk(2300, 3)), "gl": d(lv=-24, eq=[H(230)], pan=.2, w=.9, duck=1.5, pl=-17, hl=-19, **vk(2300, 3)), "ag": d(lv=-26, au={"あと": 3, "ついてくる": 3, "最後": 1}, eq=[H(170), ("pk", 230, -2.5, 1), ("hs", 7500, -3)], w=1.1, rm=-25, pl=-25, **vk(2700, 3)), "eg": d(lv=-22, eq=[H(130), ("hs", 7500, -1.5)], pan=-.28, rm=-21, pl=-17, hl=-20, **vk(2400, 1.5)), "un": d(lv=-19.5, eq=[H(130)], pan=.12, rm=-20, pl=-18, hl=-22, **vk(2400, 1.5)), "un2": d(lv=-21, eq=[H(130)], pan=-.4, rm=-20, pl=-16, hl=-20),
        "hb": d(lv=-24, eq=[H(28)], w=.6, pl=-24, hl=-20), "wd": d(lv=-27, eq=[H(300)], pan=.4, pl=-12, hl=-11), "fx": d(lv=-21, rm=-28), "_verbduck": dict(pl=2, hl=2, rm=.5)}
    if not vocal: C["mel"] = d(lv=-18, eq=[H(180), ("pk", 2600, 1, 1)], comp=(4, 2.2, 12, 140), duck=.5, pl=-18, hl=-24)
    if vocal: C["chp"]["au"] = {"あと": -30, "泳ぎだす": -30, "一糸みだれず": 2.5, "のこり": -30, "ついてくる": -30}      # 本物の歌声のかけらが、同じ節を歌う所では、計算の声は鳴らさない（同じ節を何重にも重ねると、にごる）
    else: C.pop("vch"); C.pop("vch2")
    return C
def fx():
    """千の光が、いちどに消える音: この曲の和音が、テープのように止まる（読む速さを、1から0へ落とす）"""
    o = np.zeros((int(s.dur * SR), 2), np.float32); i0 = int(s.sec((AT["消灯"] + 10) * 4) * SR)
    try: x = s.load("ts"); T_ = 1.6; t = np.arange(int(T_ * SR)) / SR; p = i0 + np.cumsum(np.clip(1 - (t / T_) ** 1.15, 0, 1)); y = np.stack([np.interp(p, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1) * (np.minimum(1, (T_ - t) / .25) ** .7)[:, None]; o[i0:i0 + len(y)] += (y / (np.abs(y).max() + 1e-6) * .6).astype(np.float32)
    except Exception as e: print("テープ停止の元の音がない", e)
    return o
VOX = dict(vx=VX, main="voc", duo=[("dbl1", -10, -.85, .2), ("dbl2", -10, .85, .2)], hold=2.0, bright=0, air=-15.5, back=[("voc2", 7.5, .75), ("voc3", 9, .85), ("eco", 6, .95)], target={"*": 1.4, "ガラスの海": 1.6, "まわれ": 1.4, "黒い穴": 1.5, "すりぬけた": 1.6, "消灯": 1.6, "暗い水": 1.6, "灯り": 1.0, "青い線": 1.4, "最後": 1.3, "ついてくる": -1, "ふれた": 1.4}, plate={"*": -18, "暗い水": -14, "灯り": -15, "ふれた": -14, "消灯": -16}, hall={"*": -24, "暗い水": -16, "灯り": -17, "ふれた": -16, "消灯": -20})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
songrun.main(globals())
