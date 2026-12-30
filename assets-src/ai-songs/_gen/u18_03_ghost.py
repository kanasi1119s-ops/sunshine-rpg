#!/usr/bin/env python3
# U18-03「ゴーストライター」（仮）— 重音テト（クリア）。184・ホ長調（きみのふりをした手紙）→ ト長調（わたしの手紙）
# 2026-12-30 10:16 人間「良い。次もブルースプリントを参考に、初めての恋が終わる時(ryo)みたいな曲を作って欲しい。aメロbメロサビと展開変わる時、ハイハットのオープンからクローズのアクセントフィルを入れて欲しい」
#   参考にしたのは、進み方と編成だけ（物語のように進む歌詞・速い生のバンドとピアノ・終わりぎわに大きな出来事）。旋律・和音・歌詞・場面・始まり方は、この曲のために書いた。
#   使わないもの: 駅・電車・ベル・雪・冬・キス・「ありがとう」「さよなら」、ゆっくりのピアノから始まる形、変ホ長調。前の曲（きみの左手が止まるまで）の、2人のピアノ・下りていく低音・半音上がる転調も使わない
# ひと言: 好きな人にたのまれて、ほかの子へのラブレターを代わりに書く歌。書いた言葉は、ぜんぶ自分の本当の気持ち
# この曲だけの決まり:
#   ① サビは5行。行の頭をつなぐと「す・き・で・し・た」。行の頭の音の高さ（ソ♯ ミ レ♯ シ ソ♯）をつなぐと、前奏の5つの音の旋律になる
#   ② 前奏の声は「う・い・え・い・あ」＝「すきでした」から、子音を消したもの。さいごの追伸で、一度だけ、言葉になる。それまでは、和音も落ちつかない所（Amaj7♯11）に置く。追伸で、はじめて主和音に着く
#   ③ 1行めの「だけで 風が 変わる」の3小節だけ、ト長調の和音になる。かくしている本当の気持ちの調が、もれている。最後のサビは、はじめからト長調
#   ④ 「どこにも いない」で、楽器がぜんぶ消える。最後は「ここに いたんだよ」で、ぜんぶ鳴る
#   ⑤ 場面が変わるたびに、ハイハットが開いて閉じる
# 使い方: python3 u18_03_ghost.py sing [voc…] | fx | render [パート…] | mix 出力.flac | scenes 曲.flac | loo 場面 | clash。PART=7 で、はじめの7場面だけ
from pk_lib import *
import u18_sounds as U
TITLE = "ゴーストライター（仮）"; BPM = 184; PART = int(os.environ.get("PART", 0))
SC = [("追伸", 2), ("前奏", 8), ("放課後", 12), ("真夜中", 8), ("サビ1", 20), ("きみの名前", 5), ("間奏", 8), ("翌日", 8), ("鳥", 9), ("サビ2", 20), ("雨のせい", 5), ("わたり廊下", 16), ("よかったね", 6), ("あふれる", 20), ("便せん", 13), ("サビ3", 20), ("ここに", 6), ("後奏", 8), ("無音", 1), ("二度目の追伸", 12)]
if PART: SC = SC[:PART]
ONLY = os.environ.get("ONLY", ""); SC = [x for x in SC if x[0] in ONLY.split(",")] if ONLY else SC      # 場面をえらんで、ためす時
KIND = {"追伸": "bridge", "前奏": "solo", "放課後": "verse", "真夜中": "pre", "サビ1": "chorus", "きみの名前": "bridge", "間奏": "solo", "翌日": "verse", "鳥": "pre", "サビ2": "chorus", "雨のせい": "bridge", "わたり廊下": "bridge", "よかったね": "bridge", "あふれる": "verse", "便せん": "bridge", "サビ3": "chorus", "ここに": "bridge", "後奏": "solo", "無音": "solo", "二度目の追伸": "outro"}
k = Kit(BPM, SC, KIND, "/tmp/song183" + (f"p{PART}" if PART else "") + (f"o{len(ONLY)}" if ONLY else ""), seed=1803, tail=4.0); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z; nm = songvoc.nm; ON = lambda n: n in AT
PEDAL = []
for n, p in dict(kt="naked", bs=22, sub=36, sm="strumL", cr=42, wl="wallL", wr="wallR", ol=136, oj=91, cho=86, pad=84, rh=74, mel=88).items(): s.use(n, p, **(dict(opt=dict(echo=0)) if n == "oj" else {}))
s.use("gk", "gospel"); s.use("gs", "gospel"); s.use("gl", 101); s.use("rd", 117); s.use("ld", "leadR"); s.use("pn", 62, ped=PEDAL); s.use("ps", 62, rc=dict(keep=1.0, bright=3.0))
CC = "Eadd9|Gmaj7|Cmaj7|Dadd9|C#m9|G#m7|Amaj9|B7sus4|Emaj7|C#7|F#m9|B7sus4|Amaj9|Am6|G#m7|C#7|F#m9|G#m7|Amaj7#11|Amaj7#11"
CHD = {"追伸": "Eadd9|B7sus4", "前奏": "Amaj7#11|Amaj7#11|G#m7|C#m9|Amaj7#11|Amaj7#11|F#m9 G#m7|B7sus4",
       "放課後": "Amaj9|C#m7|Amaj9|C#m7|F#m9|G#m7|Amaj9|C#m7|F#m9|G#m7|Amaj9|B7sus4", "真夜中": "F#m9|F#m9|G#m7|G#m7|Amaj9|A#m7b5|B7sus4|B7", "サビ1": CC, "きみの名前": "C#m9|G#m7|Amaj9|B7sus4|B7sus4",
       "間奏": "Amaj7#11|Amaj7#11|G#m7|C#m9|Amaj7#11|Am6|G#m7 C#m7|F#m9 B7sus4",
       "翌日": "Amaj9|C#m7|Amaj9|C#m7|F#m9|G#m7|Amaj9|B7sus4", "鳥": "Cmaj7|D/C|Bm7|Em9|Cmaj7|D/C|Am9|B7sus4|B7", "サビ2": CC, "雨のせい": "C#m9|G#m7|Amaj9|B7sus4|B7sus4",
       "わたり廊下": "Em9|Em9|Cmaj7|Cmaj7|Am9|Am9|B7sus4|B7|Em9|Em9|Cmaj7|Dadd9|Gadd9|Em7|Cmaj7|Cm6", "よかったね": "Gadd9|Em9|Cmaj7|Cmaj7|D7sus4|D7sus4",
       "あふれる": "Cmaj7#11|Cmaj7#11|Bm7|Em9|Am9|Cmaj7|Em9|D/F#|Am9|Cmaj7|Bm7|B7|Em9|D/F#|Gmaj7|A7|Am9|Cm6|Ebmaj7|F", "便せん": "Gadd9|D/F#|Em9|Cmaj7|G/B|Am9|Cmaj7|D7sus4|Em9|Cmaj7|G/B|Am9|D7sus4",
       "サビ3": "Gadd9|Bm7|Cadd9|G/D|Em9|Bm7|Cmaj9|D7sus4|Gmaj7|E7|Am9|D7sus4|Cmaj9|Cm6|Bm7|E7|Am9|D7sus4|Gadd9|Gadd9", "ここに": "Em9|Bm7|Cmaj9|D7sus4 D7|Em9|D7sus4", "後奏": "Cmaj7#11|Cmaj7#11|Bm7|Em9|Cmaj7#11|Cmaj7#11|Am9 Bm7|Cmaj7#11", "無音": "Cmaj7#11",
       "二度目の追伸": "Gadd9|Gadd9|Cmaj7|G/B|Am9|D7sus4|D7sus4|Gadd9|Gadd9|Gadd9|Gadd9|Gadd9"}
k.chords({n: c for n, c in CHD.items() if ON(n)})
# ============ 歌（助詞の は・へ は わ・え） ============
R8 = lambda n: " | ".join(["r4"] * n)
SING = {
    "追伸": "r1 G#4つ1 B4い1 B4し1 | B4ん1 r3", "前奏": R8(8),
    "放課後": "G#4な.5 G#4あ.5 G#4さ.5 C#5く.5 C#5ぶ.5 B4ん.5 G#4と.5 B4く.5 | G#4い.5 r.5 B4だ1 A4た.5 G#4よ.5 E4な.5 r.5 | E4りょ.5 E4お.5 G#4て.5 G#4お.5 B4あ.5 B4わ.5 B4せ.5 G#4て.5 | r.5 E4き.5 G#4み.5 G#4が1 F#4い.5 E4う1 | "
              "C#4と2t E4な2t E4り2t E4の2t A4く2t G#4ら2t | F#4す2t F#4の2t G#4あ2t B4の2t B4こ2t A4え2t | r.5 E4て.5 G#4が.5 G#4み.5 G#4お.5 B4か1 G#4い.5 | G#4て.5 r.5 B4く.5 C#5れ.5 C#5な.5 B4い.5 G#4か1 | "
              "r.5 E5い1 E5い.5 B4よ1 B4な.5 B4ん.5 | G#4て.5 r.5 B4わ.5 C#5ら1 C#5た.5 B4ら1 | r.5 G#4わ.5 B4た.5 B4し.5 B4わ.5 A4や.5 C#5く.5 C#5しゃ.5 | B4に.5 r.5 B4な.5 E5れ.5 F#5そ1 E5お.5 D#5だ.5",
    "真夜中": "r.5 A4ま.5 C#5よ1 A4な.5 A4か1 F#4つ.5 | A4く.5 A4え.5 A4の1 G#4あ.5 C#5か.5 C#5り.5 B4だ.5 | G#4け1 r.5 F#4き.5 G#4み.5 G#4の.5 B4き.5 D#5も.5 | D#5ち.5 D#5で.5 r.5 D#5か.5 B4い.5 B4て.5 D#5み.5 B4る.5 | "
              "r.5 C#5ふ.5 E5し.5 E5ぎ.5 E5だ.5 C#5な.5 C#5こ.5 E5と.5 | E5ば2t C#5が2t r2t C#5と2t E5ま2t E5ら2t | F#5な.5 E5い.5 B4だ1 B4て.5 B4こ.5 D#5れ.5 D#5わ.5 | r.5 F#5ぜ1 D#5ん.5 D#5ぶ.5 r1.5",
    "サビ1": "G#4す1.5 B4れ.5 E5ち.5 E5が.5 D#5う1 | r.5 D5だ.5 D5け.5 B4で.5 r.5 B4か1 E5ぜ.5 | ~1 D5が.5 r.5 E5か1 F#5わ1 | F#5る2.5 r1.5 | "
             "E5き1.5 E5こ.5 E5え.5 D#5る1 r.5 | r.5 D#5こ.5 C#5え.5 B4だ.5 B4け.5 r.5 C#5い.5 E5ろ.5 | ~1 C#5が.5 r.5 E5つ1 F#5く1 | ~1.5 r2.5 | "
             "D#5で1 E5き1 D#5る.5 B4な.5 G#4ら1 | r.5 G#4と.5 B4な.5 C#5り1 B4お1 C#5あ.5 | E5る1 E5き.5 F#5た1.5 E5い1 | ~1.5 r2.5 | "
             "B4し1.5 C#5ら.5 E5な.5 C#5い1 r.5 | r.5 E5か.5 F#5お.5 E5ま1 C5で1 r.5 | r.5 D#5み1 D#5て.5 F#5み1 F#5た1 | G#5い2.5 r1.5 | "
             "G#4た1.5 F#4だ.5 r.5 F#4そ.5 A4れ.5 A4だ.5 | B4け1 G#4の1 r.5 B4て.5 D#5が.5 E5み.5 | D#5で1.5 B4す2.5 | ~1.5 r2.5",
    "きみの名前": "r.5 G#4さ1 B4し.5 B4だ.5 C#5し.5 C#5に.5 C#5ん.5 | B4わ1 G#4き.5 B4み.5 B4の.5 B4な.5 D#5ま.5 D#5え.5 | r.5 B4わ.5 C#5た.5 C#5し.5 C#5わ1 E5ど.5 C#5こ.5 | C#5に.5 C#5も1 r.5 C#5い1 B4な1 | G#4い3 r1",
    "間奏": R8(8),
    "翌日": "r.5 G#4す.5 B4ご1 G#4い.5 G#4な.5 B4こ.5 C#5れ.5 | r.5 B4て.5 r.5 G#4き.5 B4み.5 B4が.5 A4い.5 G#4う.5 | r.5 G#4お.5 B4れ.5 B4の.5 B4き.5 C#5も.5 C#5ち1 | r.5 C#5そ.5 C#5の.5 B4ま.5 A4ま.5 G#4だ1 r.5 | "
            "r.5 E5ち.5 E5が.5 C#5う.5 B4よ1 r.5 B4そ.5 | E5れ.5 E5わ.5 r.5 B4わ.5 E5た.5 E5し.5 E5の.5 F#5だ.5 | ~.5 r.5 B4い.5 C#5え.5 C#5ず.5 B4に.5 G#4け.5 B4し.5 | B4ご.5 B4む.5 r.5 D#5こ.5 D#5ろ.5 F#5が.5 E5し.5 D#5た.5",
    "鳥": "D5な.5 D5ん.5 B4ど.5 B4も.5 r.5 E5か.5 D5い.5 B4て.5 | D5な.5 D5ん.5 A4ど.5 A4も.5 r.5 D5け.5 F#5し.5 F#5た.5 | r.5 B4ま.5 D5る.5 D5め.5 B4た1 r.5 B4か.5 | D5み.5 E5が1 r.5 E5と.5 G5り.5 F#5に.5 E5な.5 | "
          "E5る.5 r.5 D5て.5 D5ん.5 D5じょ1 B4ま.5 A4で.5 | r.5 D5し.5 F#5ろ.5 E5く1 r.5 D5は.5 F#5ば.5 | G5た1 E5い.5 E5て.5 r.5 C5あ.5 E5さ.5 E5ま.5 | E5で.5 r.5 B4わ.5 D5た.5 D5し.5 D5お.5 r.5 B4ね.5 | F#5か1 F#5せ.5 D#5な.5 B4い1 r1",
    "サビ2": "G#4す1.5 E5こ1 D#5し.5 r.5 B4わ.5 | D5ら.5 D5う.5 B4と1 r1 D5あ.5 E5さ.5 | ~.5 D5に.5 r.5 E5な1 F#5る1.5 | ~2.5 r1.5 | "
             "E5き1.5 E5の.5 D#5お.5 D#5の1 r.5 | r.5 D#5あ.5 B4め.5 B4ま.5 B4で.5 r.5 C#5う.5 E5た.5 | ~1 C#5に.5 r.5 E5な1 F#5る1 | ~1.5 r2.5 | "
             "D#5で1 E5あ1.5 B4た1 r.5 | r.5 G#4ひ.5 B4か.5 C#5ら1 r.5 B4こ.5 C#5の.5 | F#5そ1 E5ら.5 E5わ2.5 | ~1.5 r2.5 | "
             "B4し1.5 E5ろ1 C#5い1 r.5 | r.5 E5ま.5 F#5ま.5 E5で1 C5わ1 r.5 | r.5 D#5い1 D#5ら.5 F#5れ1 F#5な1 | G#5い2.5 r1.5 | "
             "G#4た1.5 F#4た.5 r.5 F#4ひ.5 A4と.5 A4り.5 | B4の1.5 r1 B4ひ.5 D#5と.5 E5で.5 | D#5し1 B4た3 | ~1.5 r2.5",
    "雨のせい": "r.5 G#4さ1 B4し.5 B4だ.5 C#5し.5 C#5に.5 C#5ん.5 | B4わ1 G#4き.5 B4み.5 B4の.5 B4な.5 D#5ま.5 D#5え.5 | r.5 B4に.5 C#5じ.5 C#5ん.5 C#5だ1 E5も.5 C#5じ.5 | B4わ.5 r.5 E5あ.5 C#5め.5 C#5の1 r1 | B4せ1 G#4い2 r1",
    "わたり廊下": "r1 B4わ.5 B4た.5 E5り1 D5ろ1 | D5お.5 B4か.5 B4お1 r.5 G4き.5 B4み.5 B4が.5 | B4は1 E5し1 D5る2 | ~1 r3 | r1 C5し.5 E5ろ.5 D5い1 r1 | E5ふ.5 E5う.5 C5と.5 C5お.5 r.5 A4に.5 C5ぎ.5 D5り.5 | E5し1 E5め1 B4て2 | ~1 r3 | "
                 "r1 G4あ.5 B4の.5 B4こ1 B4が1 | r.5 E5よ1 D5ん.5 B4で1 r.5 B4か.5 | E5お1 E5お1 r.5 E5あ.5 G5げ1 | F#5て2.5 r1.5 | r1 D5ゆ1 G5き1 F#5が1 | r.5 B4と.5 D5け.5 E5る.5 E5よ.5 D5お.5 D5に.5 r.5 | D5わ1 E5ら1 E5た2 | r4",
    "よかったね": "r.5 D5う.5 B4ま.5 B4く1 r.5 B4か.5 E5け.5 | D5て.5 B4た1 r.5 D5み1 B4た.5 B4い.5 | A4だ2 r2 | r1 B4よ1 D5か.5 r.5 D5た1 | B4ね3 r1 | r4", "あふれる": R8(4) + " | A4み.5 E5ぎ.5 E5て.5 D5の.5 E5い.5 D5ん.5 B4く.5 r.5 | r.5 C5ひ.5 E5だ.5 E5り.5 D5の.5 G5え.5 E5く.5 D5ぼ.5 | "
              "B4つ.5 G5ま.5 G5ず.5 F#5く.5 D5く.5 E5せ.5 E5も.5 r.5 | A4へ.5 F#5た.5 D5な.5 D5く.5 A5ち.5 F#5ぶ.5 E5え.5 D5も.5 | "
              "C5け.5 G5し.5 G5ご.5 E5む.5 A5か.5 G5し.5 D5た.5 r.5 | r.5 E5ひ.5 E5づ.5 G5け.5 E5も.5 A5ぜ.5 G5ん.5 E5ぶ.5 | "
              "B4て.5 F#5が.5 F#5み.5 E5に.5 F#5か.5 D5い.5 D5て.5 r.5 | D#5な1 F#5い.5 F#5こ.5 A5と.5 A5ば.5 F#5か.5 D#5り.5 | "
              # 1回め: 聞き取れる速さ（8分）
              "r.5 B4ぜ.5 D5ん.5 G5ぶ1.5 r.5 D5わ.5 | F#5た1 F#5し1 A5の1.5 r.5 | r.5 D5こ.5 G5と1 A5ば1 r1 | A5だ1 G5よ2.5 r.5 | "      # 「だって これは ぜんぶ――」の つづき。うしろでは、同じ言葉が、倍の速さで流れる（FASTN）
              "C5み2 r2 | Eb5つ2 r2 | G5け2 r2 | A5て.7 r3.3",      # 行の頭だけ
    "便せん": "r.5 B4て.5 D5が.5 D5み.5 D5の.5 r.5 D5か.5 B4み.5 | A4が1 r.5 A4い.5 D5ち.5 E5ま.5 D5い1 | r.5 B4の.5 E5こ1 r.5 D5て.5 B4た1 | B4は.5 E5じ1 D5め.5 B4て1 r1 | r.5 B4じ.5 D5ぶ.5 D5ん.5 D5の1 r1 | C5な.5 E5ま.5 E5え.5 D5で.5 r.5 E5か.5 C5く.5 r.5 | "
              "B4ほ.5 E5し.5 E5の.5 B4き1 D5て.5 D5お1 | r.5 D5い.5 E5ち.5 D5ま.5 B4い.5 r.5 D5の.5 E5せ.5 | E5て1.5 r2.5 | B4よ1 D5ぞ.5 D5ら.5 D5の1 r1 | D5ぽ1 B4す.5 B4と.5 B4に1 r1 | C5い.5 E5れ1 D5よ1 E5お1.5 | ~1.5 r2.5",
    "サビ3": "B4す1.5 D5れ.5 G5ち.5 G5が.5 F#5う1 | r.5 F#5だ.5 F#5け.5 D5で.5 r.5 D5か1 G5ぜ.5 | ~1 E5が.5 r.5 E5か.5 F#5わ1 r.5 | G5た2.5 r1.5 | "
             "G5き1.5 G5こ.5 G5え.5 F#5る1 r.5 | r.5 F#5こ.5 E5え.5 D5だ.5 D5け.5 r.5 E5い.5 G5ろ.5 | ~1 E5が.5 r.5 A5つ1 A5い1 | G5た1.5 r2.5 | "
             "F#5で1 G5き1 F#5る.5 D5な.5 B4ら1 | r.5 B4と.5 D5な.5 E5り1 D5お1 E5あ.5 | G5る1 G5き.5 A5た1 G5か1.5 | G5た1.5 r2.5 | "
             "D5し1.5 E5ら.5 G5な.5 E5い1 r.5 | r.5 G5か.5 A5お.5 G5ま1 Eb5で1 r.5 | r.5 F#5み1 D5た1 F#5か1 r.5 | G#5た2.5 r1.5 | "
             "B4た1.5 A4だ.5 r.5 A4そ.5 C5れ.5 C5だ.5 | D5け1 D5の1 r.5 G5こ1 F#5い.5 | D5で1 D5し.5 B4た2.5 | ~1.5 r2.5",
    "ここに": "r.5 B4さ1 D5し.5 D5だ.5 E5し.5 E5に.5 E5ん.5 | D5わ1 B4わ.5 D5た.5 D5し.5 D5の.5 r.5 D5な.5 | F#5ま.5 F#5え1 r.5 D5わ.5 E5た.5 E5し.5 E5わ.5 | r.5 G5こ1 G5こ.5 F#5に1 r1 | G5い1 G5た.5 F#5ん.5 E5だ1 D5よ1 | ~2 r2",
    "後奏": R8(8), "無音": "r4", "二度目の追伸": "r1 B4つ1 D5い1 D5し1 | D5ん1 r3 | B4あ1 D5た1 D5ま1 B4の1 | D5も1 B4じ1 B4お1 r1 | C5よ1 C5ん1 B4で1 D5み1 | A4て2 r2 | r4 | r1 B4す1 G5き2 | r.5 F#5で1.5 D5し.5 B4た1.5 | ~4 | r4 | r4"}
FASTN = sorted(k.sung({"あふれる": " | ".join([R8(12),
    "B4み.25 E5ぎ.25 E5て.25 E5の.25 G5い.25 G5ん.25 E5く.25 r.25 D5ひ.25 G5だ.25 G5り.25 E5の.25 G5え.25 E5く.25 D5ぼ.25 r.25",
    "E5つ.25 E5ま.25 E5ず.25 E5く.25 F#5く.25 F#5せ.25 F#5も.25 r.25 F#5へ.25 A5た.25 F#5な.25 r.25 F#5く.25 F#5ち.25 F#5ぶ.25 E5え.25",
    "G5け.25 G5し.25 G5ご.25 G5む.25 E5か.25 G5し.25 G5た.25 r.25 G5ひ.25 G5づ.25 G5け.25 G5も.25 A5ぜ.25 A5ん.25 G5ぶ.25 r.25",
    "E5て.25 A5が.25 A5み.25 A5に.25 A5か.25 G5い.25 G5て.25 r.25 E5な.25 G5い.25 G5こ.25 G5と.25 A5ば.25 G5か.25 E5り.25 r.25", R8(4)])})) if ON("あふれる") else []      # 「あふれる」の2回め: 倍の速さ（16分）
NOTES = k.sung({n: t for n, t in SING.items() if ON(n)}); k.lead(NOTES)
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "notes": print(len(NOTES)); sys.exit()
# ============ 道具 ============
RG = np.random.default_rng(1803); TUNE = {1: 64, 2: 59, 3: 55, 4: 50, 5: 45, 6: 40}
def ch(st, b, pat, v, lo=57, hi=76, n=4, gate=.88, reg=None, **o): k.comp(st, b, pat, v=v, reg=reg or st, lo=lo, hi=hi, n=n, gate=gate, **o)
def av_(b): return tuple([(split_(c)[0] + 11) % 12 for c in k.cs(b) if "maj" in c] + [(split_(c)[0] + 3) % 12 for c in k.cs(b) if re.search(r"m9$", c)])      # 長7度の和音では、根音のほうをぬく（低音が弾いている。旋律と声の幽霊は、長7度の音を使う）。m9 では、9番めをぬく
def avr_(b): return tuple([split_(c)[0] for c in k.cs(b) if "maj" in c] + [(split_(c)[0] + 3) % 12 for c in k.cs(b) if re.search(r"m9$", c)])      # ギターが根音を鳴らしている所では、反対に、長7度のほうをぬく
def dr(b, v=1.0, st="kt", **K): s.dr(st, b, v=v, **K)
def bass(b, pat, v=98, lo=None, gate=.94): k.bl("bs", b, pat, v, gate=gate, lo=lo)
def sub(b, pat="r---------------", v=86): k.bl("sub", b, pat, v, gate=.98, lo=26)
gS, gC, gW, gX, gO, gL = (s.gtr(n, 60 + i) for i, n in enumerate(("sm", "cr", "wl", "wr", "ol", "ld")))
def PW(c):      # 左の壁: 根音と5度
    r0, q, nm_, _ = split_(c); f6 = (r0 - 4) % 12; b5 = 7 not in q; f5 = (r0 - 9) % 12
    return (f"{f6}-x-{f6 + 2}-x-x-x" if b5 else f"{f6}-{f6 + 2}-{f6 + 2}-x-x-x") if f6 <= 7 else (f"x-{f5}-x-{f5 + 2}-x-x" if b5 else f"x-{f5}-{f5 + 2}-{f5 + 2}-x-x")
def seq(g, b, pats, v=100, sh=PW, sp=.010, d=.97, z=None, strings=None):      # 何小節かを続けて、かき鳴らす。D/U 強い・d/u ふつう・N＝次の小節の和音を先に弾く・- そこで止める・. のばす
    E = [(b * 4 + i * 4 + j * 4 / len(P.replace(" ", "")), c) for i, P in enumerate(pats) for j, c in enumerate(P.replace(" ", "")) if c != "."]; end = z if z is not None else (b + len(pats)) * 4
    for n, (q, c) in enumerate(E):
        if c == "-": continue
        nx = E[n + 1][0] if n + 1 < len(E) else end; nm_ = k.at((q // 4 + 1) * 4 + .01) if c == "N" else k.at(q + .01); S_ = sh(nm_); F = g.fr(S_); dn = c in "DdN"; o = sorted(F, reverse=True) if dn else sorted(F)[:4]
        if strings: o = [x for x in o if x in strings]
        chg = next((x for x in np.arange(np.floor(q * 2 + 1.001) / 2, nx, .5) if k.at(x + .01) != nm_ and not (c == "N" and x < (q // 4 + 1) * 4)), nx)      # 次の和音の上に、前の和音をのこさない
        g.strum(q, (min(nx, chg) - q) * d, S_, "D" if dn else "U", v * {"D": 1.06, "N": 1.08, "d": .88, "U": .94, "u": .74}[c] + RG.normal(0, 2.5), sp, only=o)
SH = lambda c: k.shape(re.sub(r"maj[79](#11)?(?=$|/)", "", re.sub(r"m9(?=$|/)", "m7", c)))      # かき鳴らしと壁は、ふつうの和音で（根音と長7度が、となりでぶつからないように）
def PWU(c): r0 = split_(c)[0]; f5 = (r0 - 9) % 12; return PW(c) if "#11" not in c else f"x-{f5}-{f5 + 2}-x-x-x"      # 前奏の和音: 左は根音と5度だけ
def SHU(c): r0 = split_(c)[0]; return SH(c) if "#11" not in c else "x-7-9-9-8-7" if r0 == 0 else k.shape(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][(r0 + 4) % 12] + "m")      # 右と、澄んだギターは、その上の短三和音（長7度のひびきを、2本のギターで作る）
def wall(b, pats, v=104): seq(gW, b, pats, v, PWU); seq(gX, b, pats, v - 4, SHU, strings=(4, 3, 2))
def tone_(c, w, lo):      # 和音の役わり（1 3 5 7 9・b＝低い音）と、オクターブ（+）
    r0, _, _, bs_ = split_(c); q = set(pcs(c)); f = lambda C, z_: next((x for x in C if (r0 + x) % 12 in q), z_); iv = {"b": (bs_ - r0) % 12, "1": 0, "3": f((4, 3, 5, 2), 0), "5": f((7, 6, 8), 0), "7": f((11, 10, 9), 0), "9": f((2,), 0)}[w[0]]
    return lo + (r0 + iv - lo) % 12 + 12 * w.count("+")
def FORM(st, b, form, v=78, lo=34, top=64, d=1.0):      # 小節を等分した型（. ＝休み、, ＝同時に）
    T = form.split(); N = len(T)
    for i, w in enumerate(T):
        if w == ".": continue
        q = b * 4 + i * 4 / N; j = next((x for x in range(i + 1, N) if T[x] != "."), N); c = k.at(q + 1e-6)
        for y in w.split(","): m = tone_(c, y, lo); m -= 12 * (m > top); s.add(st, q, (j - i) * 4 / N * d, m, v + (7 if i == 0 else 2 if i % 4 == 0 else -4) + RG.normal(0, 2))
def spec_(spec):
    q = 0.0
    for w in spec.split():
        n, d = w.split(":"); d = float(d[:-1]) / 3 if d.endswith("t") else float(d)
        if n != "r": yield q, d, n
        q += d
def PN(b, spec, v=82, oct_=False, tr=0, st="pn", beat=0.0, g=.98):      # 鍵盤の旋律。"F5:1 D5,A5:.5 r:1 …"
    for q, d, n in spec_(spec):
        for y in n.split(","): m = n2m(y) + tr; p_ = v + (5 if q % 1 < .01 else 0) + RG.normal(0, 2); s.add(st, b * 4 + beat + q, d * g, m, p_); oct_ and s.add(st, b * 4 + beat + q, d * g, m + 12 if m + 12 <= 98 else m - 12, p_ - 5)
def ped(b): c = k.cs(b); w = 4 / len(c); [PEDAL.append((b * 4 + i * w + .07, b * 4 + (i + 1) * w - .02)) for i in range(len(c))]
def octv(st, b, form, v=66, lo=57, top=91, d=.21):      # オクターブ移動（16分）
    for i, w in enumerate(form.split()):
        if w == ".": continue
        c = k.at(b * 4 + i / 4 + 1e-6); m = tone_(c, w, lo); m -= 12 * (m > top); s.add(st, b * 4 + i / 4, d if i % 2 else d * 1.8, m, v + (9 if w.count("+") else -8) + (4 if i % 4 == 0 else 0))
def octg(g, b, spec, v=88, tr=0, beat=0.0):      # オクターブ奏法（書くのは、低い方の音）
    for q, d, n in spec_(spec): m = n2m(n) + tr; a_, z_ = (3, 1) if m >= 62 else (4, 2) if m >= 55 else (5, 3); g.note(b * 4 + beat + q, d, a_, m - TUNE[a_], v); g.note(b * 4 + beat + q + .012, d, z_, m + 12 - TUNE[z_], v + 3)
def arp(b, seq_, v=78, step=.5):      # 澄んだギター: 弦の番号（1＝いちばん細い）を、順に
    F = k.shape(k.cs(b)[0]); fr = gC.fr(F); K_ = sorted(fr)
    for i, x in enumerate(seq_.split()):
        if x != ".": st = K_[min(int(x) - 1, len(K_) - 1)]; q = i * step; q < 4 and gC.note(b * 4 + q, min(1.6, 4 - q), st, fr[st], v + (5 if i % 4 == 0 else 0) + RG.normal(0, 2))
# 声の幽霊: 「すきでした」から子音を消した「う・い・え・い・あ」
GH = []
def ghost(b, spec, beat=0.0, tr=0): [GH.append((b * 4 + beat + q, d * .97, n2m(n) + tr, "ういえいあ"[i % 5])) for i, (q, d, n) in enumerate(spec_(spec))]
M1 = "G#4:1.5 E5:1.5 D#5:1 B4:1 G#4:3"; M2 = "F#4:1.5 D#5:1.5 C#5:1 B4:1 G#4:3"
PC_ = []      # えんぴつ（拍, 本数, 大きさ, 左右）
# 場面の変わり目: ハイハットが、開いて（O）→ 閉じる（X）。開く所で、キックとスネアもいっしょに打つ。6つの形
HF = {"ラスト": ("........O...O...", "..........x...x.", "........O...O..."), "ひとつ": ("........O.......", "............x...", "........O......."), "三つ": ("......O..O..", "........x..x", "......O..O.."), "おそい": ("..........O.....", "..............x.", "..........O....."),
      "ふたつ": ("..........O...O.", "............x..x", "..........O...O."), "のび": ("....O.......O...", "..........x....x", "....O.......O...")}
def hhf(b, form, v=1.12, body=True): O_, X_, B_ = HF[form]; dr(b, v, O=O_, H=X_); body and dr(b, v * .95, K=B_, S=B_)
def hits(b, pat, v=1.0, crash=None, w="D", stop=None):      # 全員で打つ。stop＝そこで、のびている音を止める（16分の番号）
    dr(b, v, K=pat, S=pat); P = pat.replace("O", w); P = P if stop is None else P[:stop] + "-" + P[stop + 1:]; wall(b, (P,), 108 * v); seq(gS, b, (P,), 94 * v, SHU); crash and [s.hit("kt", b * 4 + i / 4, crash, 108 * v) for i, c in enumerate(pat) if c == "O"][:1]
# ============ 1. 追伸（声だけ。そのあと、ハイハットが開いて閉じる） ============
if ON("追伸"): b0 = AT["追伸"]; hhf(b0 + 1, "ラスト", 1.0); s.add("bs", b0 * 4 + 6, 1.8, n2m("B1"), 92); gO.note(b0 * 4 + 6, .9, 4, 9, 84); gO.note(b0 * 4 + 7, .9, 4, 13, 90)
# ============ 2. 前奏（5つの音。声の幽霊・オクターブのギター・ピアノ） ============
IK = ("O.....O...O.O...", "O.......O.O...o.", "O.....O...O...O.", "O...O...O.O...O."); IS = ("....O.......O..-", "....O..-....O...", "....O.......O...", "....O..-.oO.O.oo")
IB = ("r-----r-----R-r-", "5---R-r-..r-5-i-", "r-----r-----R-5-", "r---5-R-r-r-7-i-"); IW = ("D.....D.....D...", "D...D.....D.D.D.", "D.....D.....D...", "D...D.....D.D.N."); IG = ("D.....D.....D.U.", "D...D.U.D.U.D.U.", "D.....D.....D.U.", "D...D.U.D.D.D.N.")
# ピアノは、5つの音を、オクターブと、あいだの和音の音で、あつく弾く
P1 = "G#4,C#5,G#5:1.5 E5,G#5,E6:1.5 D#5,G#5,D#6:1 B4,E5,B5:1 G#4,C#5,G#5:1"; P2 = "F#4,B4,F#5:1.5 D#5,F#5,D#6:1.5 C#5,F#5,C#6:1 B4,E5,B5:1 G#4,C#5,G#5:1"; PR = {0: "C#6:.5 E6:.5 D#6:.5 B5:.5", 1: "G#5:2t C#6:2t E6:2t", 2: "B5:.5 E6:.5 G#6:.5 E6:.5"}
def theme(b0, rows, v=94, gh=True):      # rows: 2小節ごとの旋律 (声とギター, ピアノ, 返事)
    for j, (m_, p_, a_) in enumerate(rows): gh and ghost(b0 + j * 2, m_); octg(gO, b0 + j * 2, m_, v - 6); PN(b0 + j * 2, p_ + " " + PR[a_], v)
AVM = (8, 4, 3)      # 前奏の合唱は、旋律（ソ♯ ミ レ♯ シ）と半音でとなりになる音をよける（ド♯ と ソ♯ だけ）
if ON("前奏"):
    b0 = AT["前奏"]; theme(b0, ((M1, P1, 0), (M2, P2, 1), (M1, P1, 2)))
    for i in range(8):
        b = b0 + i; e = i % 4; ped(b)
        if i < 7: dr(b, K=IK[e], S=IS[e]); dr(b, .9, RD="O.x.O.x.O.x.O.x." if i < 4 else "O...O...O...O..."); bass(b, IB[e], 102); sub(b, "r-------r-------", 84)
        if i < 6: FORM("pn", b, "b,b+ . 5+ 1+ . 5+ . 1+" if e % 2 == 0 else "b,b+ . 5+ . 1+ . 5+ 3+", 82, 29)
        if i in (1, 3, 5): octv("oj", b, "1 1+ . 1++ 5+ . 3+ 1++ . 5+ 1++ . 3++ . 5+ 1++", 60)
    wall(b0, (*IW, *IW[:2]), 106); seq(gS, b0, (*IG, *IG[:2]), 92, SHU)
    wall(b0 + 6, ("D...D...D...D.D.",), 106); seq(gS, b0 + 6, ("D.D.D.D.D.D.D.D.",), 92, SHU); octg(gO, b0 + 6, "A4:1 C#5:1 D#5:1 F#5:1", 98); PN(b0 + 6, "A4,C#5,A5:1 C#5,E5,C#6:1 D#5,F#5,D#6:1 F#5,B5,F#6:1", 96); FORM("pn", b0 + 6, "b,b+ 5+ b,b+ 5+", 86, 29)
    hits(b0 + 7, "O..O..O.........", 1.0, "C2", stop=10); hhf(b0 + 7, "おそい"); bass(b0 + 7, "r--r--r---------", 104); octg(gO, b0 + 7, "E5:.75 F#5:.75 E5:2.5", 98); PN(b0 + 7, "E5,A5:.75 F#5,B5:.75 E5,A5:2", 92, False, 12)
    for q, c in ((0, "C1"), (2, "C2"), (4, "C1")): s.hit("kt", (b0 + q) * 4, c, 114 if q == 0 else 104)
    for q in (0, 1, 4, 5): ch("cho", b0 + q, "O_______________", 72, 58, 75, gate=1.0, avoid=AVM)
# ============ 3. 放課後（拍を半分に感じる。はずむ低音と、短いギター） ============
if ON("放課後"):
    b0 = AT["放課後"]
    AK = ("O.....o...O.....", "O.........O..o..", "O.....o.......O.", "O..o......O....."); AS = ("........O.....-.", "...-....O.......", "........O..-....", "......-.O.....-."); AH = ("x.x.x.x.-.x.x.x.", "x.x.xxx.-.x.x.x.", "x.x.x.x.-.x.xxx.", "x.x.x...-.x.x.x.")
    AB = ("r.....r.R.5...7.", "r.......r..5.R..", "r.....r.R.....5.", "r..r....5...7.i."); AG = ("....D.......D.u.", "..D.....D.......", "....D.u.....D...", "..D.....D...D.u.")
    for i in range(12):
        b = b0 + i; e = i % 4; ped(b)
        if i in (4, 5):      # 「となりの クラスの あの子へ」は、2拍に3つ
            dr(b, .82, K=("O.....O.....", "O...O...O...")[i - 4], SS="......O.....", H="x.x.x.x.x.x."); bass(b, ("r.....5.....", "r...5...R...")[i - 4], 88, gate=.8); arp(b, ("4 3 2 1 2 3", "4 2 3 1 2 1")[i - 4], 74, 2 / 3)
        elif i == 8: dr(b, .95, K="O...............", S="O.............-."); bass(b, "r-..........5-7-", 98, gate=.8); seq(gS, b, ("D.-.............",), 86, SHU); PN(b, "A4,C#5,E5:.4 r:3.6", 88, st="ps")
        elif i == 10: dr(b, .92, K="O...O...O...O...", S="........o.o.o.o.", H="x.x.x.x.x.x.x.x."); bass(b, "r-r-r-r-r-r-r-r-", 92); seq(gS, b, ("D.....D.....D.U.",), 86, SHU)
        elif i == 11: dr(b, 1.0, K="O...O...........", S="o.o.oooo........"); hhf(b, "ふたつ"); bass(b, "r-r-r-r-r---r-..", 98); seq(gS, b, ("D...D.D.D.....D.",), 90, SHU); seq(gW, b, ("D.........D.--..",), 98)
        else: dr(b, .84, K=AK[e], S=AS[e], H=AH[e]); bass(b, AB[e], 96, gate=.62); k.strum(gC, b, AG[e], 76, d=.55)
        if i not in (4, 5, 8): ch("ps", b, ("..O.....O...O...", "O.....O.....o...", "..O...O.....O...", "O.....O...O.....")[e] if i < 10 else "O...O...O...O.O.", 74 + (6 if i > 9 else 0), 59, 76, n=3, gate=.55)
        if i >= 6: ch("rh", b, "O_______________", 58, 54, 71, gate=1.0, avoid=avr_(b) if i > 7 else av_(b))
    PN(b0 + 3, "r:3 E5:.5 G#5:.5", 72); PN(b0 + 7, "r:3 C#6:.5 B5:.5", 74)
# ============ 4. 真夜中（机の明かり。エレピと、えんぴつの音。だんだん上がっていく） ============
if ON("真夜中"):
    b0 = AT["真夜中"]
    for i in range(8):
        b = b0 + i; e = i % 2
        if i < 6: FORM("rh", b, ("1 5 3+ 5 7+ 5 3+ 5", "1 5 9+ 5 7+ 5 3+ 5")[e], 70 + i * 2, 42, 74)
        if i < 4: dr(b, .72, K="O.......o.......", SS="........O.......", H=("..x...x...x...x.", "..x...x...x.x.x.")[e]); bass(b, ("r-------------..", "r---------5-----")[e], 82); PC_.extend([(b * 4 + q, n_, .5, p_) for q, n_, p_ in (((.5, 3, -.3), (2.5, 5, .2)) if e == 0 else ((1, 4, .1), (3, 3, -.2)))])
        elif i < 6: dr(b, .84 + .06 * (i - 4), K="O...O...O...O...", S=("........O.......", "........o.o.oooo")[i - 4], H="x.x.x.x.x.x.x.x."); bass(b, "r-r-r-r-r-r-r-r-", 88 + 4 * (i - 4)); sub(b, "r---------------", 74); ch("ps", b, "O...O...O...O...", 72 + 6 * (i - 4), 60, 77, n=3, gate=.6)
    seq(gS, b0 + 2, ("D...............", "D...............", "D.....D.....D...", "D.....D.D.D.D.D."), 80, SHU)
    hits(b0 + 6, "O...O.....O...O.", .96, "C2"); bass(b0 + 6, "r---r-----r---5-", 98); PN(b0 + 6, "B4,E5,A5:1 B4,E5,A5:1.5 B4,E5,A5:1 A4,D#5,F#5,B5:.5", 88); k.quiet((b0 + 7) * 4 - .02, (b0 + 7) * 4 + .4); hhf(b0 + 7, "おそい")      # 「ぜんぶ」は、伴奏を止めて、声だけ。そのあと、ハイハットが開いて閉じる
# ============ 5. サビ（1行めの「だけで 風が 変わる」は、ト長調の世界。4行めで上がって、5行めは、そっと言う） ============
C1K = ("O.....O...O.....", "O...O.....O.O...", "O.........O.....", "O.....O.O......."); C1S = ("....O.......O...", "....O..-....O...", "........O.......", "....O...o.O.O.OO")
C2K = ("O.O.....O.....O.", "O.....O...O.....", "O.O...O.....O...", "O...O...O.O....."); C2S = ("....O..-....O...", "....O.......O.-.", "....O..-....O...", "....O..-o.o.OOOO")
C4K = ("O.....O.....O...", "O.....O.....O...", "O...O...O...O...", "O..O..O.O.......")
WCH = ("D.....D...D.....", "D.....D...D...D.", "D...............", "D.....D.D.......", "D...D.....D...D.", "D.....D.....D...", "D...D.....D...N.", "......D.D.D.D.D.", "D...D...D...D...", "D...D...D.....D.", "D...D...D...D...", "D.....D.D.D.D.D.", "D.....D.....D...", "D.....D.....D...", "D...D...D...D.D.", "D..D..D.D.......")
SCH = ("D...D.U.D.U.D.U.", "D...D.U.D.U.D.U.", "D.......D.....U.", "D...D.U.D.......", "D.U.D...D.U.D.U.", "D...D.U.D...D.U.", "D.U.D...D.U.D.N.", "....D.U.D.D.D.D.", "D...D...D...D.U.", "D...D...D.U.D.U.", "D...D...D...D.U.", "D...D.U.D.D.D.D.", "D...D.U.D...D.U.", "D...D.U.D...D.U.", "D.D.D.D.D.D.D.D.", "D..D..D.D.......")
BCH = ("r-----r-R-r-5-r-", "r---r-R-..r-5-7-", "r-------5---R---", "r-----r-5-R-5-r-", "r-r-..r-R-5-r-r-", "r-----r-R---5-i-", "r-r-..R-r-r-5-i-", "r-r-r-r-5-5-R-R-", "r---3---5---R---", "r---5---R---i---", "r---3---5---R---", "r---5---r-r-R-5-", "r-----r-----R-5-", "r-----r-----5-i-", "r-r-r-r-r-r-R-R-", "r--r--r-r-------")
K2 = dict(L1=(("O...O...O.O.....", "O.....O...O...O.", "O...O...O.O.....", "O.....O.O......."), ("....O.......O..-", "....O..-....O...", "....O.......O.-.", "....O..oo.O.OOOO")), L2=(("O.O...O...O...O.", "O...O.O...O.....", "O.O...O...O...O.", "O...O...O.O....."), ("....O.......O...", "....O..-....O.-.", "....O.......O...", "....O...oooo.OOO")))      # 2番と最後のサビの、足と手の型
def refrain(n, hard=1.0, leak=True, two=False, tr=0):
    b0 = AT[n]; C1K, C1S, C2K, C2S = (*K2["L1"], *K2["L2"]) if two else (globals()["C1K"], globals()["C1S"], globals()["C2K"], globals()["C2S"])
    for i in range(16):
        b = b0 + i; e = i % 4; L = i // 4; ped(b)
        if L == 0: dr(b, hard, K=C1K[e], S=C1S[e]); dr(b, .9 * hard, **(dict(RD="O.x.O.x.O.x.O.x.") if e != 2 else dict(RB="O...O...O...O...")))
        elif L == 1: dr(b, hard, K=C2K[e], S=C2S[e]); e < 3 and dr(b, .92 * hard, HH="O.o.O.o.O.o.O.o."); e == 3 and dr(b, .9 * hard, RD="O.x.O.x.........")
        elif L == 2: dr(b, hard, K="O...O...O...O..." if e < 3 else "O...O...O.O.O...", S="....O.......O..." if e < 3 else "....O...o.o.OOOO", RB="O...O...O...O..." if e < 3 else "O...O...........", H="..x...x...x...x.")
        else: dr(b, hard, K=C4K[e], S=("....O.......O...", "....O.......O..-", "o.o.o.o.O.O.O.O.", "O..O..O.O.......")[e]); e < 2 and dr(b, .9 * hard, T4="..x...x...x.x...", RD="O...O...O...O...")
        bass(b, BCH[i], 102); sub(b, "r-------r-------" if i != 15 else "r---------------", 85)
        FORM("pn", b, ("b,b+ . 5+ 1+ . 5+ 1+ 5+", "b,b+ . 5+ . 1+ 5+ . 1+")[e % 2] if i != 15 else "b,b+ . . . . . . .", 84, 29)
        if i not in (3, 7, 11, 15): ch("ps", b, ("..O...O.....O...", "..O...O...O.....", "O.....O.....O...")[i % 3], 76, 60, 77, n=3, gate=.6)
        if L == 0 and e and leak: octv("oj", b, ("", "1+ . 1++ . 5+ . 1++ 5+ . . 3++ . 5+ . 1++ .", "1+ 1++ . . 5+ . 3++ . . 1++ 5+ . 3++ . 5+ .", ". . 3+ 3++ . . 5+ . 1++ . 5+ . 3+ 5+ 1++ .")[e], 66); ch("pad", b, "O_______________", 74, 60, 78, gate=1.0, avoid=avr_(b) + ((11,) if tr and i == 2 else ()))      # かくしている調が、もれる3小節だけ、電子の音
        if L in (0, 1, 3): ch("cho", b, "O_______________", 74, 58, 75, gate=1.0, avoid=avr_(b) + ((11,) if tr and i == 2 else ()))
    wall(b0, WCH, 106 * hard); seq(gS, b0, SCH, 92, SHU)
    PN(b0 + 3, "r:2.5 A5:.5 D6:.5 F#6:.5" if not tr else "r:2.5 B5:.5 D6:.5 G6:.5", 82); PN(b0 + 7, "r:1.5 E5:.5 A5:.5 B5:.5 E6:.5 F#6:.5", 84, tr=tr); PN(b0 + 11, "r:1.5 A5:.5 F#5:.5 E5:.5 B5:1", 84, tr=tr); PN(b0 + 15, "C#5,G#5,C#6:.75 C#5,G#5,C#6:.75 C#5,G#5,C#6:2.5", 92, True, tr)
    for q, c in ((0, "C1"), (2, "C2"), (4, "C1"), (8, "C2"), (12, "C1"), (15, "C2")): s.hit("kt", (b0 + q) * 4, c, 114 if q == 0 else 102)
    # 5行め: そっと言う
    c0 = b0 + 16
    for i in range(4):
        b = c0 + i; ped(b); FORM("pn", b, ("b,b+ . 5+ . 1+ . 3+ .", "b,b+ . 5+ . 1+ . 5+ .", "b,b+ . 5+ . 1+ 3+ 5+ .", "b,b+ . . . . . . .")[i], 74, 29); bass(b, ("r-------------..", "r-------5-------", "r---------------", "r-------........")[i], 88); sub(b, "r---------------" if i < 3 else "r-------........", 74)
        i < 2 and dr(b, .78, K="O.......O.......", SS="........O.......", H="x...x...x...x..."); ch("cho", b, "O_______________", 66, 58, 75, gate=1.0, avoid=av_(b) if i < 2 or tr else AVM) if i < 3 else None
    seq(gS, c0, ("D...............", "D...............", "D...............", "D...........-..."), 84, SHU); [arp(c0 + i, "4 . 3 . 2 . 1 2", 70) for i in (0, 1)]; PN(c0, "C#5,E5:4", 72, tr=tr); PN(c0 + 1, "B4,D#5:4" if not tr else "C5,G5:4", 72); s.hit("kt", (c0 + 2) * 4, "C2", 84); dr(c0 + 2, .8, K="O...............")
    hhf(c0 + 3, "ラスト")
if ON("サビ1"): refrain("サビ1"); c0 = AT["サビ1"] + 18; ghost(c0, "G#4:1 E5:1 D#5:1 B4:1 G#4:2", 2.0)
# ============ 6. きみの名前（「いない」で、ぜんぶ消える） ============
if ON("きみの名前"):
    b0 = AT["きみの名前"]
    for i in range(3): b = b0 + i; ped(b); dr(b, .92, K=("O.......O.....O.", "O.......O.......", "O...O...O...O...")[i], S=("....O.......O...", "....O.......O.-.", "....O...o.o.oooo")[i], H="x.x.x.x.x.x.x.x."); bass(b, "r-r-r-r-r-r-r-r-", 94); sub(b, "r---------------", 78); FORM("pn", b, "b,b+ 5+ 1+ 5+ b+ 5+ 1+ 5+", 78, 29); ch("ps", b, "O...O...O...O...", 72 + 4 * i, 60, 77, n=3, gate=.55)
    b = b0 + 3; dr(b, 1.0, K="O..O............", S="O..O............"); bass(b, "r--r-...........", 102); PN(b, "A4,E5,B5:.75 A4,E5,B5:.7 r:2.5", 90); seq(gS, b0, ("D.....D.....D...", "D.....D.....D...", "D.....D.D.D.D.D.", "D..D-..........."), 88, SHU); wall(b0 + 2, ("D.......D...D...", "D..D-..........."), 100); s.hit("kt", b0 * 4, "C1", 96)
    k.quiet(b * 4 + 1.75, (b0 + 5) * 4); hhf(b0 + 4, "ラスト", 1.1); gO.note((b0 + 4) * 4 + 2, .9, 4, 9, 88); gO.note((b0 + 4) * 4 + 3, .9, 4, 13, 94); s.add("bs", (b0 + 4) * 4 + 2, 1.9, n2m("B1"), 98)
# ============ 7. 間奏（幽霊の声と、ギターが、かけ合う） ============
if ON("間奏"):
    b0 = AT["間奏"]; theme(b0, ((M1, P1, 2), (M2, P2, 1)), 98); ghost(b0 + 4, "G#4:1.5 E5:1.5 D#5:1 C5:1 A4:3"); octg(gO, b0 + 4, "G#4:1.5 E5:1.5 D#5:1 C5:1 A4:.5 C5:.5 E5:1 F#5:1", 100); PN(b0 + 4, "G#4,C#5,G#5:1.5 E5,G#5,E6:1.5 D#5,G#5,D#6:1 C5,E5,C6:1 A4,C5,A5:1 E5,A5:.5 C6:.5 E6:.5 F#6:.5", 98)
    for i in range(8):
        b = b0 + i; e = i % 4; ped(b)
        if i < 7: dr(b, K=(C2K[e] if i < 4 else IK[e]), S=IS[e]); dr(b, .9, RD="O.x.O.x.O.x.O.x." if i < 4 else "O...O...O...O..."); bass(b, IB[(e + 1) % 4] if e % 2 else IB[e], 104); sub(b, "r-------r-------", 85)
        FORM("pn", b, "b,b+ . 5+ 1+ . 5+ . 1+" if e % 2 == 0 else "b,b+ . 5+ . 1+ . 5+ 3+", 82, 29) if i < 6 else None
        if i in (1, 3): octv("oj", b, "1 1+ . 1++ 5+ . 3+ 1++ . 5+ 1++ . 3++ . 5+ 1++", 62)
        if i < 5: ch("cho", b, "O_______________", 74, 58, 75, gate=1.0, avoid=AVM if "#11" in k.cs(b)[0] else av_(b))
    wall(b0, (*IW, *IW[:2], "D...D...D...D...", "D..D..D...-....."), 106); seq(gS, b0, (*IG, *IG[:2], "D.D.D.D.D.D.D.D.", "D..D..D...-....."), 92, SHU)
    octg(gO, b0 + 1, "r:2 G#4:.5 B4:.5 E5:.5 B4:.5", 90); octg(gO, b0 + 3, "r:2 C#5:2t B4:2t G#4:2t", 90); octg(gO, b0 + 6, "B4:1 D#5:1 E5:1 G#5:1", 100); PN(b0 + 6, "B4,D#5,B5:1 D#5,F#5,D#6:1 E5,G#5,E6:1 G#5,B5,G#6:1", 98); FORM("pn", b0 + 6, "b,b+ 5+ b,b+ 5+", 86, 29)
    b = b0 + 7; dr(b, K="O..O..O.........", S="O..O..O........."); bass(b, "r--r--r-----....", 104); PN(b, "A4,C#5,G#5:.75 A4,C#5,G#5:.75 A4,E5,B5:1.5 r:1", 92); octg(gO, b, "E5:.75 E5:.75 F#5:1.5 r:1", 98); hhf(b, "おそい")
    for q, c in ((0, "C1"), (2, "C2"), (4, "C1"), (6, "C2")): s.hit("kt", (b0 + q) * 4, c, 114 if q == 0 else 102)
# ============ ゴスペル・チョップス（2026-12-30 12:47 人間「ゴスペルチョップスタイルのドラムサウンドちょっと作ってみて」。書き方は tools/prosound/gospel.py） ============
import gospel as GP
def gchop(beat, per, txt, v0=0, v1=None, push=0.0, st="gk"):      # gs＝太鼓だけになる所（大きめに混ぜる）
    T = GP.parse(txt); v1 = v0 if v1 is None else v1; pv = None
    for i, c in enumerate(T):
        u = i / max(1, len(T) - 1); acc = c.startswith("!"); same = pv is not None and c == pv and c not in ".[" and per >= 4
        for z_ in c.strip("!"):
            if z_ == ".": continue
            n_, v = GP.LET[z_]; v = min(125, v + 22) if acc else v; s.ev[st].append((float(beat + i / per - push / 1000 / s.b * np.sin(np.pi * u) + RG.normal(0, .006)), n_, float(np.clip(v + v0 + (v1 - v0) * u - (8 if same else 0) + RG.normal(0, 3), 10, 126))))
        pv = c
# ============ 刻んだ声（ボイスチョップ） ============
CP = []      # 声のかけら: (拍, 長さ, 高さ, かな, 強さ, 左右)
def vch(b, sy, pi, v=100, pan=.22):      # 1小節を16に分けて、テトの声を 1文字ずつ刻む（. 休み・- のばす）
    S_, P_ = sy.split(), pi.split(); assert len(S_) == len(P_) == 16, (sy, len(S_), len(P_))
    for i, (a, p_) in enumerate(zip(S_, P_)):
        if a in ".-": continue
        L = 1
        while i + L < 16 and S_[i + L] == "-": L += 1
        CP.append((b * 4 + i / 4, L / 4 * .93, n2m(p_), a, v * (1.0 if i % 3 == 0 else .86), pan * (1 if len(CP) % 2 else -1) * (0 if L > 2 else 1)))
def cbase(p_): return p_ if 62 <= p_ <= 81 else p_ - 12 if p_ > 81 else p_ + 12
def cbank(): K_ = sorted({(a, cbase(p_)) for _, _, p_, a, _, _ in CP}); return [(1 + 3 * i, 2.0, p_, a) for i, (a, p_) in enumerate(K_)]      # かけらの もと（1文字ずつ、ていねいに歌わせる）
# ============ 8. 翌日（きみが読んでいる。太鼓は、タムで前に進む） ============
if ON("翌日"):
    b0 = AT["翌日"]; TK = ("O...O...O...O...", "O...O...O...O.O."); TT = ("..x..x.x..x..x..", "..x..x.x..x.x.xx"); TB = ("r..r..R.r..r..5.", "r..r..5.R..5..i.")
    for i in range(8):
        b = b0 + i; e = i % 2; ped(b)
        if i < 7: dr(b, .92, K=TK[e], SS="....O.......O..." if i < 4 else "." * 16, S="." * 16 if i < 4 else "....O.......O..."); dr(b, .84, **{"T4": TT[e], "T3": "......x......x.." if e else "." * 16}); i >= 4 and dr(b, .85, H="x.x.x.x.x.x.x.x.")
        bass(b, TB[e] if i < 7 else "r-r-r-r-r---r-..", 96, gate=.7 if i < 7 else .94); ch("ps", b, ("O.....O...O.....", "..O...O.....O...")[e], 78, 59, 76, n=3, gate=.5)
        if i >= 4: ch("cho", b, "O_______________", 66, 58, 74, gate=1.0, avoid=avr_(b)); sub(b, "r-------r-------", 76)
    seq(gS, b0 + 4, ("D.....D.....D.U.", "D...D.U.D...D.U.", "D.....D.....D.U.", "D...D.D.D.....D."), 88, SHU); wall(b0 + 6, ("D.......D.......", "D.D.D.D.D.--...."), 98)
    PN(b0 + 1, "r:2.5 G#5:.5 C#6:.5 B5:.5", 76); PN(b0 + 3, "r:3 E5:.5 G#5:.5", 76); PN(b0 + 7, "r:1 D#6:.25 C#6:.25 B5:.25 A5:.25 F#5:.25 E5:.25 D#5:.25 B4:.25 r:1", 86)      # 消しゴムが、ころがる
    dr(b0 + 7, .98, K="O...O...........", S="o.o.oooo........"); hhf(b0 + 7, "ふたつ"); s.hit("kt", (b0 + 4) * 4, "C1", 96)
# ============ 9. 鳥（丸めた紙が、鳥になる。わたしの調＝ト長調の、夢の中） ============
def birds(b, v=70, n=16, lo=74, hi=91, seed=0):      # 羽ばたき: 高い和音の音を、左右に散らしながら、ふるえるように
    R_ = np.random.default_rng(seed + int(b * 7)); P_ = [p_ for p_ in range(lo, hi + 1) if p_ % 12 in pcs(k.cs(b)[0]) and p_ % 12 != split_(k.cs(b)[0])[0]]
    for i in range(n): i % 4 != 3 and s.add("gl", b * 4 + i * 4 / n, .22, int(P_[(i * 3 + R_.integers(0, 3)) % len(P_)]), v - 14 * (i % 4) + R_.normal(0, 4))
if ON("鳥"):
    b0 = AT["鳥"]
    for i in range(9):
        b = b0 + i; e = i % 2; ped(b)
        if i < 8: dr(b, .80 + .025 * i, K=("O.........O.....", "O.....O.........")[e], S="........O......." if i < 6 else "....O.......O..." if i == 6 else "....O.......o.oo", H=("x...x...x...x...", "x...x...x.x.x...")[e]); bass(b, ("r-------------..", "r-------5-----..")[e] if i < 6 else "r-r-r-r-r-r-r-r-", 86 + i); sub(b, "r---------------", 78)
        if i < 8: ch("cho", b, "O_______________", 72, 58, 75, gate=1.0, avoid=avr_(b)); ch("pad", b, "O_______________", 74, 60, 78, gate=1.0, avoid=avr_(b)); birds(b, 60 + 2 * i, seed=1)
        if i < 8: FORM("pn", b, ("b . 5+ 1+ 5+ . 1++ .", "b . 5+ 3+ 5+ . 1++ .")[e], 76 + i, 31, 80)
        if i in (1, 3, 5): octv("oj", b, ". . 1+ 1++ . . 5+ . 1++ . 5+ . 3+ 5+ 1++ .", 60)
    seq(gS, b0 + 4, ("D...............", "D.......D.......", "D...D...D...D...", "D.D.D.D.D.D.D.D."), 86, SHU); wall(b0 + 6, ("D...............", "D.......D.D.D.--"), 100)
    b = b0 + 8; hits(b, "O..O..O.........", 1.0, "C2", stop=8); bass(b, "r--r--r-........", 102); PN(b, "B4,D#5,A5:.75 B4,D#5,A5:.75 B4,F#5,B5:.5 r:2", 90); hhf(b, "ラスト")
# ============ 10. サビ2 ============
if ON("サビ2"):
    refrain("サビ2", 1.03, True, True); b0 = AT["サビ2"]; [birds(b0 + i, 62, seed=2) for i in (1, 2, 3, 6, 14)]; c0 = b0 + 18; ghost(c0, "G#4:1 E5:1 D#5:1 B4:1 G#4:2", 2.0)
# ============ 11. 雨のせい（しずくが、落ちてくる。だれもいなくなるのではなく、にじんでいく） ============
if ON("雨のせい"):
    b0 = AT["雨のせい"]
    for i in range(3): b = b0 + i; ped(b); dr(b, .9 - .05 * i, K=("O.......O.....O.", "O.......O.......", "O.......O.......")[i], S=("....O.......O...", "....O.......O...", "....O...........")[i], H="x.x.x.x.x.x.x.x." if i < 2 else "x...x...x......."); bass(b, "r-r-r-r-r-r-r-r-" if i < 2 else "r-------5-----..", 92 - 4 * i); sub(b, "r---------------", 76); FORM("pn", b, "b,b+ 5+ 1+ 5+ b+ 5+ 1+ 5+" if i < 2 else "b,b+ . 5+ . 1+ . 5+ .", 78 - 3 * i, 29); i < 2 and ch("ps", b, "O...O...O...O...", 70, 60, 77, n=3, gate=.55)
    seq(gS, b0, ("D.....D.....D...", "D.....D.....D...", "D...............", "D..............."), 84, SHU); ped(b0 + 3); ped(b0 + 4); FORM("pn", b0 + 3, "b,b+ . . . 5+ . . .", 64, 29); FORM("pn", b0 + 4, "b,b+ . . . . . . .", 58, 29); bass(b0 + 3, "r-------------..", 78); [ch("cho", b0 + q, "O_______________", 62 - 6 * q, 58, 75, gate=1.0, avoid=avr_(b0 + q)) for q in range(5)]; s.hit("kt", b0 * 4, "C1", 92)
    hhf(b0 + 4, "ラスト", .5); RD_ = np.random.default_rng(77); [s.add("rd", b0 * 4 + 8 + q + RD_.uniform(0, .3), .8, int(RD_.choice([76, 78, 80, 83, 85, 88])), 66 - 3 * q + RD_.normal(0, 6)) for q in range(12)]      # 雨のしずく
# ============ 12. わたり廊下（走る足音は、ピアノの左手。だんだん明るくなって、「笑った」で、いちばん光る） ============
if ON("わたり廊下"):
    b0 = AT["わたり廊下"]
    for i in range(15):
        b = b0 + i; e = i % 2; ped(b); FORM("pn", b, ("1 5 1+ 5 1+ 5 1+ 5", "1 5 3+ 5 1+ 5 3+ 5")[e] if i < 12 else ("b,b+ 5+ 1+ 5+ 3+ 5+ 1+ 5+"), 58 + 1.8 * i, 34, 70)
        if 4 <= i < 12: dr(b, .52 + .04 * (i - 4), K="O...o...O...o...", **(dict(H="..x...x...x...x.") if i >= 8 else {})); bass(b, "r-------------.." if i < 8 else "r-------r-----..", 72 + 2 * i)
        if i >= 8: ch("cho", b, "O_______________", 58 + 2 * (i - 8), 58, 75, gate=1.0, avoid=avr_(b)); ch("rh", b, "O_______________", 58, 54, 71, gate=1.0, avoid=avr_(b))
        if i >= 12: dr(b, .92, K="O.......O.......", S="....O.......O..." if i < 14 else "....O...o.o.OOOO", H="x...x...x...x..."); bass(b, "r-----r-r-----5-", 98); sub(b, "r---------------", 80); birds(b, 58 if i < 14 else 66, seed=3)
    seq(gS, b0 + 8, ("D...............", "D...............", "D.......D.......", "D...D...D.D.D.D.", "D.....D...D.D.U.", "D.....D...D.D.U.", "D.....D.D.D.D.D."), 82, SHU); wall(b0 + 11, ("........D.D.D.D.", "D...............", "D...............", "D.......D.......")[0:4], 100); PN(b0 + 12, "D5,G5,B5:1 r:3", 80); PN(b0 + 13, "r:3 G6:.5 A6:.5", 76)
    s.hit("kt", (b0 + 12) * 4, "C1", 92); s.hit("kt", (b0 + 14) * 4, "C2", 88); k.quiet((b0 + 15) * 4 - .02, (b0 + 16) * 4)
# ============ 13. よかったね（ぜんぶ止まる。声と、ピアノの1音だけ） ============
if ON("よかったね"):
    b0 = AT["よかったね"]; [PEDAL.append(((b0 + q) * 4, (b0 + q) * 4 + 3.8)) for q in range(3)]; PN(b0, "G3:3.8", 50); PN(b0 + 1, "E3,B3:3.8", 48); PN(b0 + 2, "C3,G3:3.8", 46); gchop((b0 + 5) * 4 + 2, 4, "ssS12k3k", -16, 6)
# ============ 14. あふれる（手紙に書かなかった本音が、早口であふれる。はじめ＝「すきでした」を さかさまに刻んだ声／1回め＝8分／2回め＝16分／おわり＝行の頭「み・つ・け・て」だけを さけぶ。太鼓は、ゴスペル・チョップス） ============
# 2026-12-30 14:24 人間「鳥が飛ぶ急にボカロ感無さそうなんだけど…」で、バンドと太鼓だけの間奏（鳥が飛ぶ）を、声が主役の場面に作りなおした
MG1 = "B4:1.5 G5:1.5 F#5:1 D5:1 B4:3"; MG2 = "A4:1.5 F#5:1.5 E5:1 D5:1 B4:3"; PG1 = "B4,E5,B5:1.5 G5,B5,G6:1.5 F#5,B5,F#6:1 D5,G5,D6:1 B4,E5,B5:1"; PG2 = "A4,D5,A5:1.5 F#5,A5,F#6:1.5 E5,A5,E6:1 D5,G5,D6:1 B4,E5,B5:1"
def ladder(b, n, v=62): [octv("oj", b + q, ("1 1+ . 1++ 5+ . 3+ 1++ . 5+ 1++ . 3++ . 5+ 1++", ". 1+ 1++ . 3+ . 5+ 1++ . 1+ 3++ . 5+ 1++ . 5+")[q % 2], v) for q in range(n)]
if ON("あふれる"):
    b0 = AT["あふれる"]; B = lambda n: (b0 + n) * 4; NR = lambda b: (11, 7, 6) if "#11" in k.cs(b)[0] else avr_(b)
    # 1〜4小節: 刻んだ声。ギター・ピアノ・低音・太鼓も、同じ「3・3・3・3・4」で打つ。声が止まると、太鼓が同じリズムで答える
    vch(b0, "た . た た . た し . し し . し で . で で", "B4 . B4 B5 . B4 G5 . G5 G4 . G5 F#5 . F#5 F#4"); vch(b0 + 1, "き . き き . き す - - - . . . . . .", "D5 . D5 D6 . D5 B4 B4 B4 B4 . . . . . .")
    vch(b0 + 2, "た . た た . た し . し し . し で . で で", "A4 . A4 A5 . A4 F#5 . F#5 F#4 . F#5 E5 . E5 E5"); vch(b0 + 3, "き . き き . き す . . . す . す . す す", "D5 . D5 D6 . D5 B4 . . . D5 . F#5 . A5 B5")
    gchop(B(0), 4, "[KC]hs[KS]hk[KS]hs[KS]hk[KS]hsk", 0, 2); gchop(B(1), 4, "[KS]hs[KS]hk[KS].", 0); gchop(B(1) + 2, 4, "!Sk11k23k", 2, 8, 0, "gs"); gchop(B(2), 4, "[KD]hs[KS]hk[KS]hs[KS]hk[KS]hsk", 0, 3); gchop(B(3), 4, "[KS]hs[KS]hk[KS].", 2); gchop(B(3) + 2, 4, "!S12k34k5", 2, 10, 0, "gs")
    R3 = ("B4,E5,B5:.75 B4,E5,B5:.75 G5,B5,G6:.75 G5,B5,G6:.75 F#5,B5,F#6:1", "D5,G5,D6:.75 D5,G5,D6:.75 B4,E5,B5:2.5", "A4,D5,A5:.75 A4,D5,A5:.75 F#5,A5,F#6:.75 F#5,A5,F#6:.75 E5,A5,E6:1", "D5,G5,D6:.75 D5,G5,D6:.75 B4,E5,B5:.5 r:2")
    for i in range(4):
        b = b0 + i; ped(b); PN(b, R3[i], 96); bass(b, "r.rr.rr.rr.rr.rr" if i % 2 == 0 else "r.rr.rr---......", 104, gate=.72); sub(b, "r-------r-------" if i % 2 == 0 else "r-------........", 86); FORM("pn", b, "b,b+ . . . . . . .", 84, 29); ch("cho", b, "O_______________", 74, 58, 76, gate=1.0, avoid=NR(b)); ch("pad", b, "O_______________", 74, 60, 78, gate=1.0, avoid=NR(b))
    wall(b0, ("D..D..D..D..D...", "D..D..D.........", "D..D..D..D..D...", "D..D..D.-......."), 98); seq(gS, b0, ("D..D..D..D..D...", "D..D..D.........", "D..D..D..D..D...", "D..D..D.-......."), 92, SHU)
    # 5〜12小節: 言葉（8分）。行のまん中で、バンドが1拍だけ止まり、太鼓がすきまを埋める
    GA = "[Kb].hs[Sb].hk.sKh[Sb]."; G1 = ("!S1", "!12", "!S2", "!34"); G2 = ("!2k[Kb].[Sb]shk.sKh[Sb]shk", "[KC].hs[Sb].hk.sKh[Sb]shk", "!4k[Kb].[Sb]shk.sKh[Sb]shk", "[KD].hs[Sb].hk")
    for j in range(4):
        q = b0 + 4 + j * 2; gchop(q * 4, 4, GA, -6 + 2 * j); gchop(q * 4 + 3.5, 4, G1[j], 4, 8, 0, "gs"); gchop(q * 4 + 4, 4, G2[j], -6 + 2 * j)
        for e in (0, 1):
            b = q + e; hole = e == 1 and j in (0, 2); ped(b); bass(b, ("r-r-R-r-r-R-r-..", "r-R-r-r-5-r-R-..")[j % 2] if e == 0 else "..r-r-R-r-r-R-5-" if hole else "r-r-R-r-r-5-R-i-", 98 + 2 * j, gate=.8); sub(b, "r-----r-----r-.." if e == 0 else "..r-----r-------" if hole else "r-----r-----r---", 82)
            FORM("pn", b, "b,b+ 5+ 1+ 5+ b+ 5+ 1+ ." if e == 0 else ". 5+ 1+ 5+ b+ 5+ 3+ 5+" if hole else "b,b+ 5+ 1+ 5+ b+ 5+ 3+ 5+", 72 + 3 * j, 29, 72); ch("ps", b, "..O...O...O....." if e == 0 else "....O...O.....O.", 74 + 2 * j, 60, 77, n=3, gate=.45)
            ch("cho", b, "O_______________", 62 + 3 * j, 58, 75, gate=1.0, avoid=avr_(b)); j >= 2 and birds(b, 54 + 4 * j, seed=11)
        s.hit("gk", q * 4, ("C1", "C2")[j % 2], 92) if False else None
    wall(b0 + 4, ("D.....D.....D.-.", "..D...D.....D...", "D.....D.....D.-.", "D.....D.....D...", "D.....D...D.D.-.", "..D...D...D.D...", "D...D...D...D.-.", "D...D...D...D.D."), 98); seq(gS, b0 + 4, ("D...D.U.D...D.-.", "..D.D.U.D.U.D.U.", "D...D.U.D...D.-.", "D...D.U.D.U.D.U.", "D.U.D.U.D.U.D.-.", "..D.D.U.D.U.D.U.", "D.D.D.D.D.D.D.-.", "D.D.D.D.D.D.D.D."), 86, SHU); [octv("oj", b0 + 4 + q_, ("1 1+ . 1++ 5+ . 3+ 1++ . 5+ 1++ . 3++ . . .", ". . 1+ 1++ . 5+ . 1++ 3+ . 5+ 1++ . 5+ . 1++")[q_ % 2], 50 + 2 * q_) for q_ in range(8)]
    # 13〜16小節: 同じ言葉を、倍の速さで。まわりの音は、いったんへらして、声と、足音のようなキックと、上がっていく低音だけにする
    for i in range(4):
        b = b0 + 12 + i; ped(b); dr(b, .86 + .05 * i, K="O...O...O...O..." if i < 3 else "O.O.O.O.O.O.O.O.", **(dict(H="..x...x...x...x.") if i < 2 else dict(H="x.x.x.x.x.x.x.x.") if i == 2 else {})); bass(b, "r---------------" if i < 2 else "r-------r-------" if i == 2 else "r---r---r-r-r-r-", 90 + 5 * i); sub(b, "r---------------", 78 + 3 * i)
        ch("ps", b, "O...O...O...O...", 66 + 5 * i, 60, 78, n=3, gate=.4); ch("cho", b, "O_______________", 60 + 6 * i, 58, 76, gate=1.0, avoid=avr_(b)); ch("pad", b, "O_______________", 60 + 6 * i, 60, 78, gate=1.0, avoid=avr_(b)); FORM("pn", b, "b,b+ . . . . . . ." if i < 2 else "b,b+ . 5+ . 1+ . 5+ .", 66 + 6 * i, 29, 74); birds(b, 50 + 6 * i, seed=12)
    gchop(B(15) + 2, 4, "sSs1S2k3", 0, 14, 0, "gs"); wall(b0 + 14, ("D...............", "D.......D.D.D.D."), 96); seq(gS, b0 + 14, ("D...............", "D...D...D.D.D.D."), 86, SHU); octg(gO, b0 + 15, "A5:4", 92, -12)
    # 17〜20小節: 「み」「つ」「け」「て」。1小節に1発ずつ、上がっていく。間は、ぜんぶ太鼓。さいごは、声が、人には出せない高さまで かけ上がって、止まる
    for q, (g_, p_) in enumerate((("C5:4", "C5,E5,G5,C6:2"), ("Eb5:4", "Eb5,G5,A5,Eb6:2"), ("G5:4", "G5,Bb5,D6,G6:2"), ("A5:2", "A5,C6,F6,A6:2"))): octg(gO, b0 + 16 + q, g_, 102, -12 if q > 1 else 0); PN(b0 + 16 + q, p_, 100)
    gchop(B(16), 4, "[KSC].sS12kk S123k45k", 2, 8, 0, "gs"); gchop(B(17), 4, "[KSD].sSQ1kk S234k55k", 3, 9, 0, "gs"); gchop(B(18), 3, "[KSC].k !S1k !S2k !3!4!5", 2, 10, 6, "gs"); gchop(B(19), 4, "[KSD]kk!Skk!4k[KSH].......", 4, 10, 0, "gs")
    vch(b0 + 19, ". . . て . て て . て . . . . . . .", ". . . C6 . C6 F6 . A6 . . . . . . .", 104)
    for i in range(4):
        b = b0 + 16 + i; ped(b); bass(b, "r-------r-r-r-r-" if i < 3 else "r-------........", 106); sub(b, "r---------------" if i < 3 else "r-------........", 88); FORM("pn", b, "b,b+ . . . . . . .", 92, 29)
        if i < 3: ch("cho", b, "O_______________", 78, 58, 76, gate=1.0, avoid=avr_(b)); birds(b, 72, seed=5)
    wall(b0 + 16, ("D...............", "D...............", "D...............", "D.......--......"), 108); seq(gS, b0 + 16, ("D...............", "D...............", "D...............", "D.......--......"), 94, SHU)
# ============ 15. 便せん（はじめて、自分の名前で書く。ピアノと声から、星がともっていく） ============
if ON("便せん"):
    b0 = AT["便せん"]
    for i in range(13):
        b = b0 + i; e = i % 2; ped(b); i < 12 and FORM("pn", b, ("b . 5+ . 1++ . 5+ .", "b . 5+ 1+ 3+ . 5+ .")[e] if i < 6 else ("b . 5+ 1+ 3+ 5+ 1++ 5+", "b . 5+ 1+ 5+ 1+ 3+ 1+")[e], 62 + 2 * i, 31, 78)
        if i >= 3: ch("rh", b, "O_______________", 56 + i, 54, 71, gate=1.0, avoid=avr_(b))
        if i >= 6: s.add("gl", b * 4 + (0, 2.5)[e], 1.2, (90, 86, 83, 88, 91, 86, 90)[i - 6], 60 + 3 * (i - 6)); ch("pad", b, "O_______________", 60 + 2 * (i - 6), 60, 78, gate=1.0, avoid=avr_(b)); bass(b, "r-------------.." if i < 9 else "r-----r-r-----5-" if i < 12 else "r-r-r-r-r-r-r-..", 78 + 3 * (i - 6)); sub(b, "r---------------", 68 + 2 * (i - 6))
        if 9 <= i < 12: dr(b, .66 + .08 * (i - 9), K="O.......O.......", SS="....O.......O...", H="x.x.x.x.x.x.x.x."); ch("cho", b, "O_______________", 62 + 3 * (i - 9), 58, 75, gate=1.0, avoid=avr_(b)); birds(b, 56 + 4 * (i - 9), seed=6)
    seq(gS, b0 + 9, ("D.......D.......", "D.....D.....D...", "D...D...D...D.D.", "D.D.D.D.D.....D."), 84, SHU); b = b0 + 12; dr(b, 1.0, K="O...O...........", S="o.o.OOOO........"); wall(b, ("D.......--......",), 102); hhf(b, "ラスト"); FORM("pn", b, "b,b+ 5+ 1+ 5+ b,b+ . . .", 90, 29)
# ============ 16. サビ3（わたしの調。和音は、まっすぐに。5行めで、はじめて落ちつく所に着く） ============
if ON("サビ3"): refrain("サビ3", 1.06, True, True, 3); b0 = AT["サビ3"]; [birds(b0 + i, 66, seed=7) for i in (0, 1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 13, 14)]; [octv("oj", b0 + i, OV_, 64) for i, OV_ in ((5, "1+ . 1++ . 5+ . 1++ 5+ . . 3++ . 5+ . 1++ ."), (9, "1+ 1++ . . 5+ . 3++ . . 1++ 5+ . 3++ . 5+ ."), (13, ". . 3+ 3++ . . 5+ . 1++ . 5+ . 3+ 5+ 1++ ."))]
# ============ 17. ここに（「どこにも いない」では消えた楽器が、「ここに」で、ぜんぶ鳴る） ============
if ON("ここに"):
    b0 = AT["ここに"]
    for i in range(3): b = b0 + i; ped(b); dr(b, .94, K=("O.......O.....O.", "O.......O.......", "O...O...O...O...")[i], S=("....O.......O...", "....O.......O.-.", "....O...o.o.OOOO")[i], H="x.x.x.x.x.x.x.x."); bass(b, "r-r-r-r-r-r-r-r-", 96); sub(b, "r---------------", 80); FORM("pn", b, "b,b+ 5+ 1+ 5+ b+ 5+ 1+ 5+", 82, 29); ch("ps", b, "O...O...O...O...", 76 + 3 * i, 60, 77, n=3, gate=.55)
    seq(gS, b0, ("D.....D.....D...", "D.....D.....D...", "D.....D.D.D.D.D."), 90, SHU); wall(b0 + 2, ("D.......D...D...",), 102); s.hit("kt", b0 * 4, "C1", 98)
    b = b0 + 3; ped(b); hits(b, "..O...O.O.......", 1.06, "C1"); s.hit("kt", b * 4 + .5, "C2", 112); bass(b, "..r---r-r-------", 108); sub(b, "..r-------------", 88); PN(b, "r:.5 C5,G5,A5,D6:1 C5,G5,A5,D6:.5 C5,F#5,A5,D6:2", 100); gchop(b * 4 + 2.5, 4, "S1k2k5", 0, 8)
    for i in (4, 5): b = b0 + i; ped(b); dr(b, 1.02, K="O...O...O.O.O...", S="....O.......O..-" if i == 4 else "....O...o.o.OOOO"); dr(b, .95, RD="O.x.O.x.O.x.O.x."); bass(b, "r-r-r-r-r-r-r-r-", 106); sub(b, "r-------r-------", 88); FORM("pn", b, "b,b+ . 5+ 1+ . 5+ . 1+", 88, 29); ch("cho", b, "O_______________", 78, 58, 76, gate=1.0, avoid=avr_(b)); birds(b, 70, seed=8)
    wall(b0 + 4, ("D...D.....D.D.D.", "D...D...D.D.D.D."), 108); seq(gS, b0 + 4, ("D...D.U.D.U.D.U.", "D.D.D.D.D.D.D.D."), 94, SHU); s.hit("kt", (b0 + 4) * 4, "C1", 112)
# ============ 18. 後奏（落ちつかない和音のまま、ぴたっと閉じる） ============
if ON("後奏"):
    b0 = AT["後奏"]; [(ghost(b0 + j * 2, m_), octg(gO, b0 + j * 2, m_, 98), PN(b0 + j * 2, p_ + " " + a_, 98)) for j, (m_, p_, a_) in enumerate(((MG1, PG1, "E6:.5 G6:.5 F#6:.5 D6:.5"), (MG2, PG2, "B5:2t E6:2t G6:2t"), (MG1, PG1, "D6:.5 G6:.5 B6:.5 G6:.5")))]
    for i in range(7):
        b = b0 + i; e = i % 4; ped(b); dr(b, 1.0, K=IK[e] if i < 6 else "O...O...O...O...", S=IS[e] if i < 6 else "o.o.o.o.OOOO.OOO"); i < 6 and dr(b, .92, RD="O.x.O.x.O.x.O.x."); bass(b, IB[e] if i < 6 else "r-r-r-r-r-r-r-r-", 106); sub(b, "r-------r-------", 88); i < 6 and FORM("pn", b, "b,b+ . 5+ 1+ . 5+ . 1+", 84, 29); i < 6 and ch("cho", b, "O_______________", 78, 58, 76, gate=1.0, avoid=(11, 7, 6) if "#11" in k.cs(b)[0] else avr_(b)); i < 6 and birds(b, 70, seed=9)
    ladder(b0, 6, 64); wall(b0, (*IW, *IW[:2], "D...D...D...D.D.", "O..O..O..-......".replace("O", "D")), 108); seq(gS, b0, (*IG, *IG[:2], "D.D.D.D.D.D.D.D.", "D..D..D..-......"), 94, SHU); octg(gO, b0 + 6, "C5:1 E5:1 F#5:1 A5:1", 102, 0); PN(b0 + 6, "C5,E5,C6:1 E5,G5,E6:1 F#5,B5,F#6:1 A5,D6,A6:1", 98)
    gchop((b0 + 3) * 4 + 2, 4, "S1k2k3k5", 0, 6); b = b0 + 7; dr(b, 1.05, K="O..O..O.........", S="O..O..O........."); s.hit("kt", b * 4, "C1", 114); s.hit("kt", b * 4 + 1.5, "C2", 114); bass(b, "r--r--r-........", 108); PN(b, "G5,B5,G6:.75 F#5,B5,F#6:.75 B4,E5,B5:.7 r:1.8", 100); octg(gO, b, "G5:.75 F#5:.75 B4:.7 r:1.8", 102, 0); k.quiet(b * 4 + 2.3, (b + 1) * 4); hhf(b, "ひとつ", 1.1)
    for q, c in ((0, "C1"), (2, "C2"), (4, "C1")): s.hit("kt", (b0 + q) * 4, c, 114)
# ============ 19〜20. 二度目の追伸（声だけ。ピアノは、そっと。さいごの5つの音で、はじめて、言葉と主和音がそろう） ============
if ON("二度目の追伸"):
    b0 = AT["二度目の追伸"]
    for q, n_, v in ((2, "C3,G3,E4", 50), (3, "B2,G3,D4", 48), (4, "A2,E3,C4,G4", 50), (5, "D3,A3,C4,G4", 48)): PN(b0 + q, n_ + ":3.9", v); PEDAL.append(((b0 + q) * 4 + .05, (b0 + q) * 4 + 3.9))
    b = b0 + 7; PEDAL.extend(((b * 4 + 1, b * 4 + 4.3), (b * 4 + 4.5, b * 4 + 6.35), (b * 4 + 6.5, b * 4 + 19))); [s.add("pn", b * 4 + q, d, n2m(n_), v) for q, d, n_, v in ((1, 3, "B4", 58), (2, 2.2, "G5", 64), (4.5, 1.8, "F#5", 60), (6, .45, "D5", 56), (6.5, 9, "B4", 56), (6.55, 9, "G3", 52), (6.6, 9, "D4", 48), (6.55, 9, "G2", 50), (9, 6, "G5", 42), (10, 5, "D6", 38))]
# ============ 新しい音をステムにする ============
def custom(only=()):
    N = int(s.dur * SR); W = lambda n: not only or n in only; sv = lambda n, o: sf.write(s.path(n), (o * (.9 / max(1e-6, float(np.abs(o).max())))).astype(np.float32), SR, subtype="PCM_24")
    if W("pc") and PC_:      # えんぴつ（書く手の動き。1つの線ごとに、強さが変わる）
        o = np.zeros((N, 2), np.float32)
        for j, (q, n_, g, p) in enumerate(PC_): U.put(o, s.sec(q), U.pencil(n_, s.b / 4 * 1.0, j), g, p)
        sv("pc", o)
    if W("chp") and CP and os.path.exists(s.path("cbk")):      # 声のかけら: もとの歌を、母音の頭で切りそろえて、ならべる
        x = sf.read(s.path("cbk"), dtype="float32", always_2d=True)[0].mean(1); BK = {(a, p_): s.sec(q) for q, _, p_, a in cbank()}; o = np.zeros((N, 2), np.float32); lead = .040; f1, f2 = int(.004 * SR), int(.016 * SR)
        for q, d_, p_, a, v, pn in CP:
            c = cbase(p_); ra = 2 ** ((p_ - c) / 12); t0 = BK[(a, c)] - lead * ra; n_ = int((lead + d_ * s.b) * SR); y = np.interp(t0 * SR + np.arange(n_) * ra, np.arange(len(x)), x).astype(np.float32); body = y[int(lead * SR):]; y *= .16 / (np.sqrt((body ** 2).mean()) + 1e-4) * v / 100; y[:f1] *= np.linspace(0, 1, f1); y[-f2:] *= np.cos(np.linspace(0, np.pi / 2, f2)) ** 2; i0 = int((s.sec(q) - lead) * SR)
            if i0 >= 0 and i0 + n_ < N: o[i0:i0 + n_, 0] += y * np.cos((pn + 1) * np.pi / 4) * 1.41; o[i0:i0 + n_, 1] += y * np.sin((pn + 1) * np.pi / 4) * 1.41
        sv("chp", o); print(f"  声のかけら {len(CP)}音")
# ============ 調声 ============
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]
    if KIND[n] == "chorus": return ("!" if L >= .95 or x["head"] else "") + ("/" if up and x["midi"] >= x["prev"] + 7 else "") + ("~" if L >= 1.9 else "")
    if n in ("追伸", "二度目の追伸"): return "~" if L >= 1.9 else ""
    if n == "あふれる": return ("!" if x["head"] or L >= .9 else "") + ("?" if L <= .3 and not x["head"] else "") + ("~" if L >= 2 else "")
    return ("?" if L <= .5 and not x["head"] and q % 1 > .01 else "") + ("/" if up and x["midi"] >= x["prev"] + 4 and L >= .9 else "") + ("~" if L >= 1.9 else "")
VX = k.vox(); VX.N["voc"] = NOTES; PCS = lambda b, d=0: [x for x in pcs(k.at(b)) if not ("maj" in k.at(b) and x == (split_(k.at(b))[0] + 11) % 12)] or pcs(k.at(b))      # ハモリは、長7度の音をよける（合唱とギターの根音と、となりになるので）
CHO = [n for n in ("サビ1", "サビ2", "サビ3") if ON(n)]; CN = [e for e in NOTES if k.where(e[0])[0] in CHO and e[0] < (AT[k.where(e[0])[0]] + 16) * 4 - .1]; AF = AT.get("あふれる", 0) * 4; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN; VO = "clear"
VX.N["voc2"] = sorted(sum((VX.under(NOTES, PCS, (AT[n] + a) * 4 - .6, (AT[n] + z_) * 4 - .6) for n in CHO for a, z_ in ((2, 4), (4, 8), (10, 12), (14, 16))), [])); GH.sort(); VX.N["gho"] = GH
CL = dict(sCons=1.5, zCons=1.0, consMain=1, burst=1.1, rCons=.9)
LDC = {c_: v for ks, v in (("あいうえおん", .012), ("かきくけこ", .045), ("たてと", .036), ("ちつ", .052), ("さしすせそ", .056), ("はひふへほ", .046), ("ばびぶべぼだでどがぎぐげご", .032), ("ざじずぜぞづぢ", .042), ("まみむめもなにぬねの", .038), ("らりるれろ", .030), ("わやゆよ", .034)) for c_ in ks}      # 子音の長さ（秒）
def fastpass():      # 「あふれる」の2回め（16分）: 1文字ずつ ていねいに歌わせて、母音の頭を拍に合わせ、つぎの子音まで すきまなく つなぐ（はじめから16分で歌わせると、子音がつぶれて、言葉にならなかった）。左右に、少しずれた2人ぶん
    if not FASTN: return
    K_ = sorted({(p_, w) for _, _, p_, w in FASTN}); VX.sing("fs0", [(1 + 3 * i, .75, p_, w) for i, (p_, w) in enumerate(K_)], VO, lambda x: "!", {}, [], human=.0, ends=False, more=dict(human=.0, hCons=1.8) | CL)
    x = sf.read(s.path("fs0"), dtype="float32", always_2d=True)[0].mean(1); BK = {c: s.sec(1 + 3 * i) for i, c in enumerate(K_)}; y = np.zeros((int(s.dur * SR), 2), np.float32); st, ov = s.b / 4, .024; fo = int(ov * SR)
    for ch_, (dl, ra) in enumerate(((0.0, 1.0), (.021, 1.005))):
        for i, (q, d_, p_, w) in enumerate(FASTN):
            l = LDC.get(w[0], .04); nx = FASTN[i + 1] if i + 1 < len(FASTN) and FASTN[i + 1][0] - q < .3 else None; e = st - (LDC.get(nx[3][0], .04) if nx else .008); t0 = BK[(p_, w)]; n1, n2 = int(l * SR), int((e + ov) * SR); c = np.interp(t0 * SR + (np.arange(n1 + n2) - n1) * ra, np.arange(len(x)), x).astype(np.float32); c[:fo] *= np.sin(np.linspace(0, np.pi / 2, fo)) ** 2; c[-fo:] *= np.cos(np.linspace(0, np.pi / 2, fo)) ** 2; b_ = x[int(t0 * SR):int((t0 + .08) * SR)]; c *= .15 / (np.sqrt((b_ ** 2).mean()) + 1e-4); i0 = int((s.sec(q) + dl) * SR) - n1; y[i0:i0 + len(c), ch_] += c; y[i0:i0 + len(c), 1 - ch_] += .25 * c
    sf.write(s.path("fst"), y * (.9 / np.abs(y).max()), SR, subtype="PCM_24"); print(f"  倍の速さの言葉 {len(FASTN)}音", flush=True)
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({n: v for n, v in {"追伸": (-.30, -.30), "放課後": (-.26, -.06), "真夜中": (-.22, .16), "サビ1": (.24, .34), "きみの名前": (-.06, -.20), "翌日": (-.20, .02), "鳥": (-.10, .20), "サビ2": (.26, .36), "雨のせい": (-.08, -.26), "わたり廊下": (-.36, .16), "よかったね": (-.34, -.44), "あふれる": (.06, .40), "便せん": (-.38, .10), "サビ3": (.32, .46), "ここに": (.06, .40), "二度目の追伸": (-.32, -.40)}.items() if ON(n)})
    c = [n for n in CHO]; DY = [x for x in DY if not any(AT[n] * 4 + 63.9 <= x[0] < AT[n] * 4 + 80 for n in c)] + sum(([[AT[n] * 4 + 64, -.12], [AT[n] * 4 + 70, -.06], [AT[n] * 4 + 78, -.14]] for n in c), []); DY = sorted(DY)      # サビの5行めは、そっと言う
    if W("voc"): VX.sing("voc", NOTES, VO, tune, {"verse": 9, "pre": 11, "chorus": 15, "bridge": 10, "outro": 11}, DY, more=dict(human=.18, hCons=1.8) | CL)
    if W("fst"): fastpass()
    if W("dbl1") and CN: VX.sing("dbl1", CN, VO, tune, {"chorus": 10}, [], human=.4, more=SV_(.2, .985) | CL)
    if W("dbl2") and CN: VX.sing("dbl2", CN, VO, tune, {"chorus": 10}, [], human=.4, more=SV_(.2, 1.02) | CL)
    if W("voc2") and VX.N["voc2"]: VX.sing("voc2", VX.N["voc2"], VO, lambda x: "", {"chorus": 9}, [], human=.3, more=SV_(.45, .97) | CL)
    if W("cbk") and CP: VX.sing("cbk", cbank(), VO, lambda x: "!", {}, [], human=.0, ends=False, more=dict(hCons=1.8) | CL)
    if W("gho") and GH: VX.sing("gho", GH, VO, lambda x: "~" if x["len"] >= 1.9 else "", {"solo": 12, "chorus": 10}, [], human=.2, more=SV_(.35, 1.0))
k.melodize(NOTES)
# ============ 混ぜる ============
LOUD = {"追伸": -19, "前奏": -11.2, "放課後": -14.6, "真夜中": -15.4, "サビ1": -10.6, "きみの名前": -14, "間奏": -11.0, "翌日": -13.8, "鳥": -13.2, "サビ2": -10.5, "雨のせい": -15, "わたり廊下": -16, "よかったね": -23, "あふれる": -10.8, "便せん": -16, "サビ3": -10.2, "ここに": -11.6, "後奏": -10.8, "無音": -50, "二度目の追伸": -23}
KTGT = [-4, 0, -2, -3, -3.4, -4.4, -6.2, -8.6, -13]; TOP = 0.0; MONO = 130; KICKS = ("kt", "gk", "gs"); BASSES = ("bs", "sub"); LEADS = {"前奏": ["pn"], "間奏": ["pn"], "あふれる": ["chp"], "後奏": ["pn"], "*": []}; SKIP = ("mel", "cbk", "fs0"); FADE = 1.6; RAMP = .02; LUFS = -13.5; DESC = "仮（重音テト。好きな人にたのまれて、ほかの子へのラブレターを代わりに書く歌）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    C = {"kt": d(lv=-19.5, tr=(2, 0), peak=17, rm=-24, pl=-27, hl=-33), "gk": d(lv=-17.8, eq=[("hs", 7000, 1)], tr=(1, 0), peak=14, rm=-25, pl=-28), "gs": d(lv=-15.8, eq=[("hs", 7000, 1)], tr=(1, 0), peak=14, rm=-22, pl=-25), "gl": d(lv=-27, eq=[H(500), ("hs", 9000, -2)], w=1.3, duck=.6, pl=-13, hl=-12, **vk(3000, 3)), "rd": d(lv=-28, eq=[H(400)], w=1.3, pl=-12, hl=-10), "ld": d(lv=-22, pan=-.2, pl=-18, hl=-20), "bs": d(lv=-19.5, eq=[H(45), ("pk", 800, -1.5, .8), ("pk", 2600, -2, .9), ("lpf", 6500)], comp=(-3, 3, 8, 90), w=.6, lo=150, duck=1.5), "sub": d(lv=-24, eq=[H(25), ("lpf", 700)], duck=2),
        "pn": d(lv=-20, eq=[H(60), ("pk", 300, -1.5, 1), ("pk", 3000, 1, .9), ("hs", 8000, 1)], w=.9, pan=-.12, rm=-20, pl=-20, hl=-23, au={"前奏": 1.5, "間奏": 1.5, "あふれる": -1.0, "後奏": 1.5, "サビ1": -1.0, "サビ2": -1.0, "サビ3": -1.0}, **vk(2300, 3)), "ps": d(lv=-23.5, eq=[H(180), ("pk", 420, -1.5, 1), ("pk", 3200, -1, 1)], w=.6, pan=.38, rm=-20, pl=-22, **vk(2600, 4)),
        "rh": d(lv=-23, au={"真夜中": -1.5}, eq=[H(110), ("pk", 350, -1.5, 1)], w=1.0, pan=-.12, rm=-20, pl=-18, hl=-22, **vk(2200, 2)), "wl": d(lv=-21, au={"あふれる": -1.5}, eq=[H(90), ("pk", 300, -2, 1), ("pk", 3200, -1.5, 1), ("hs", 9000, -1.5)], pan=-.88, rm=-24, pl=-26, **vk(2500, 4)), "wr": d(lv=-21, au={"あふれる": -1.5}, eq=[H(110), ("pk", 300, -2, 1), ("pk", 3200, -1.5, 1), ("hs", 9000, -1.5)], pan=.88, rm=-24, pl=-26, **vk(2500, 4)),
        "sm": d(lv=-23.5, eq=[H(160), ("pk", 420, -1.5, 1)], pan=-.5, rm=-22, pl=-24, **vk(2500, 3)), "cr": d(lv=-23, eq=[H(140), ("pk", 420, -1.5, 1)], pan=.45, rm=-20, pl=-21, hl=-26, **vk(2400, 2)), "cho": d(lv=-25, eq=[H(220), ("pk", 400, -2, 1)], w=1.2, pl=-18, hl=-20, **vk(2000, 3)),
        "oj": d(lv=-25, au={"あふれる": -1.5}, eq=[H(300), ("pk", 3400, -1.5, 1), ("hs", 9000, -2)], w=1.1, pan=-.15, duck=.8, pl=-15, hl=-18, **vk(2500, 4)), "ol": d(lv=-22.5, eq=[H(160), ("pk", 420, -1.5, 1), ("hs", 7000, -1)], comp=(-3, 3, 6, 80), pan=.22, rm=-22, pl=-18, hl=-21), "pad": d(lv=-24.5, eq=[H(200), ("pk", 350, -2, 1)], w=1.2, pl=-18, hl=-18, duck=1, **vk(2300, 3)),
        "gho": d(lv=-20.5, eq=[H(230), ("pk", 900, -1, 1), ("hs", 7000, 1)], w=1.1, pan=-.05, rm=-20, pl=-12, hl=-12), "pc": d(lv=-31, pan=.1, rm=-18), "chp": d(lv=-15.5, eq=[H(240), ("pk", 1000, -1, 1), ("pk", 3600, 1.5, 1), ("hs", 9000, 1)], comp=(-3, 3, 4, 60), w=1.0, rm=-26, pl=-17, hl=-22), "fst": d(lv=-28, eq=[H(420), ("pk", 1800, 1.5, .9), ("lpf", 9000)], comp=(-3, 4, 4, 60), w=1.2, pl=-14, hl=-18), "_verbduck": dict(pl=2, hl=2, rm=.5)}
    if not vocal: C["mel"] = d(lv=-18)
    return C
LIFT = [(n, a, z_, g) for n, a, z_, g in (("放課後", 0, 2, .8), ("放課後", 8, 10, 1.6), ("真夜中", 0, 2.4, .8), ("真夜中", 7, 7.9, 1.2), ("鳥", 1.9, 4, 2.2), ("鳥", 6, 8.2, 2.4), ("雨のせい", 1.9, 4, 1.6), ("わたり廊下", 7.9, 10, 1.4), ("わたり廊下", 12, 15, 2.6), ("サビ3", 5.5, 8, 2.2), ("サビ3", 11, 16, 1.4), ("ここに", 0, 3, 2.4)) if ON(n)]      # 混ぜると埋もれる句だけ、少し上げる
VOX = dict(vx=VX, main="voc", space=5.5, lift=[((AT[n] + a) * 4, (AT[n] + z_) * 4, g) for n, a, z_, g in LIFT], duo=[("dbl1", -10, -.85, .2), ("dbl2", -10, .85, .2)], hold=2.0, bright=0, air=-15.5, back=[("voc2", 7.5, .75)], target={"*": 2.5, "追伸": 8, "放課後": 4.2, "真夜中": 3.8, "サビ1": 3.4, "きみの名前": 4.4, "翌日": 3.8, "鳥": 3.4, "サビ2": 3.4, "雨のせい": 4.6, "わたり廊下": 4.6, "よかったね": 9, "あふれる": 3.9, "便せん": 4.6, "サビ3": 3.4, "ここに": 3.6, "二度目の追伸": 9}, plate={"*": -17, "追伸": -13, "放課後": -23, "真夜中": -20, "きみの名前": -15, "翌日": -22, "鳥": -17, "雨のせい": -15, "わたり廊下": -16, "よかったね": -13, "あふれる": -23, "便せん": -16, "二度目の追伸": -13}, hall={"*": -23, "追伸": -14, "放課後": -29, "真夜中": -25, "きみの名前": -17, "翌日": -28, "鳥": -22, "雨のせい": -16, "わたり廊下": -19, "よかったね": -13, "あふれる": -30, "便せん": -18, "二度目の追伸": -13})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "fx": custom(sys.argv[2:]); sys.exit()
songrun.main(globals())
