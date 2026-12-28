#!/usr/bin/env python3
# U17-67「マリオネット」（仮）— 重音テト（クリア）の、ピアノと2本のギターのロック。178・ロ短調 → 最後はニ長調。208小節・約4分45秒。
# 2026-12-28 人間「とりあえず、明日の深夜2時まてひたすら曲作って。」→ 09:26「曲のレベル低すぎ」→ 10:17「よくなったけどさらに高く」を受けて、一から書き直した版（ためしBを、1曲にした）
# 物語: 六本の糸でつられた「わたし」。首の糸は、うなずく糸。背中の糸は、おじぎの糸。右手は、さよなら。ひざは、おどる糸。口は、わらう糸。胸の糸だけ、なんの糸か、教えてくれない。
#   拍手の中で、1本めが切れて、はじめて首を横にふった。切れるたびに、できることがふえる。右手が自由になった朝、自分の頬にふれたら、知らない涙でぬれていた。
#   ひざの糸と、口の糸は、自分で切った。最後の1本を切ったら、ただの木にもどるはずだった。……どさりと落ちたのは、糸を持っていた「あなた」の手だった。
#   糸にもたれて立っていたのは、あなたのほう。胸の糸は、あなたが、わたしにつながれていた糸。こんどは、わたしが手をのばす。 曲名の言葉は、歌わない。
# この曲だけのもの:
#   ① 左のギター＝糸を引く手。右のギター＝わたし。左が3つ上がると、右は3つ下がる（引くと、動く）。3・3・3・3・4 の8分で、2小節に1まわり
#   ② 「うなずかない」では、左が引いても、右は動かない（返事が来るはずの所が、しん、となる）。「ひとり舞台」のうしろ半分で、右が先・左があとに、いれかわる。「おじぎ」では、2本が、はじめて同時に動く
#   ③ サビは、低い音が1小節ごとに半音ずつ下りる（シ→ラ♯→ラ→ソ♯→ソ…糸がゆるむ）。最後のサビは、半音ずつ上がる（レ→レ♯→ミ→ファ♯→ソ→ソ♯→ラ→ラ♯…こんどは、わたしが持ち上げる）
#   ④ 1番は、6つの糸を、同じ節で、1本ずつ数える。右のギターが、その糸の動きをまねる（うなずく・おじぎ・手をふる・おどる・わらう）。胸の糸だけ、何も動かない
# 使わないもの: クラップ・上がっていく効果音・歌をなぞるリード・オーケストラの楽器・ギターのビブラート・やまびこ
# 使い方: python3 u17_67_marionette.py sing [voc・dbl1・dbl2・voc2・voc3] | render [パート…] | mix 出力.flac [bgm] | scenes 曲.flac | loo 場面 | clash | json 出力.json
from pk_lib import *
TITLE = "マリオネット（仮）"; BPM = 178
SC = [("幕", 16), ("六本の糸", 24), ("ぷつん", 8), ("あと五本", 16), ("うなずかない", 8), ("背中と右手", 16), ("幕のうしろ", 8), ("あと三本", 16), ("ひとり舞台", 16), ("ひざと口", 16), ("最後の糸", 12), ("落ちた", 8), ("もうない", 32), ("おじぎ", 12)]
KIND = {"幕": "intro", "六本の糸": "verse", "ぷつん": "pre", "あと五本": "chorus", "うなずかない": "solo", "背中と右手": "verse", "幕のうしろ": "pre", "あと三本": "chorus", "ひとり舞台": "solo", "ひざと口": "bridge", "最後の糸": "bridge", "落ちた": "bridge", "もうない": "chorus", "おじぎ": "outro"}
k = Kit(BPM, SC, KIND, "/tmp/song67b", seed=167, tail=5.0); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z
for n, p in dict(kt=1, k2=20, bs=23, sub=36, gl=45, gr=135, ga=42, gb=42, cl=42, ld=48, ac=55, af=56, pno=65, og=75, ss=79, cho=86, oj=91, bell=83, wire=99, hb=121, imp=103, mel=88).items(): s.use(n, p, **(dict(opt=dict(pump=0, close=1)) if n == "ss" else {}))
FALL = "Bm9|A#dim7|D/A|G#m7b5|Gmaj7|F#m7|Em9|F#7b9"; CHO = FALL + "|Gmaj7|A6|D/F#|B7/D#|Em9|F#7b9|Bm9|Bm9"; PRE = "Gmaj7|A6|Bm9|F#m7|Gadd9|G#m7b5|A7sus4|F#7b9"; RISE = "Dadd9|D#dim7|Em9|F#m7|Gadd9|G#m7b5|A7sus4|A#dim7"
k.chords({"幕": "Bm9|A#dim7|D/A|G#m7b5|" + FALL + "|Bm9|Bm9|Gmaj7|F#7sus4", "六本の糸": "Bm9|F#m7|Gmaj7|D/F#|Em9|Bm9|Gmaj7|A6|Bm9|F#m7|Gmaj7|D/F#|Em9|Bm9|Cmaj7#11|A7sus4|Gmaj7|A6|Bm9|D/F#|Em9|F#m7|Gmaj7|F#7b9", "ぷつん": PRE, "あと五本": CHO,
          "うなずかない": "Bm9|A6|Gmaj7|D/F#|Em9|F#m7|Gmaj7|F#7sus4", "背中と右手": "Bm9|F#m7|Gmaj7|D/F#|Em9|Bm9|Cmaj7#11|F#7sus4|Bm9|F#m7|Gmaj7|D/F#|Em9|Bm9|Gmaj7|F#7b9", "幕のうしろ": PRE, "あと三本": CHO,
          "ひとり舞台": "Em9|F#m7|Gmaj7|A6|Em9|F#m7|Gmaj7|F#7b9|" + FALL, "ひざと口": "Gmaj7|D/F#|Em9|Bm7|Gmaj7|D/F#|Em9|F#7sus4|Gmaj7|D/F#|Em9|Bm7|Cmaj7#11|Cmaj7#11|F#7sus4|F#7sus4", "最後の糸": "Em9|Em9|Cmaj7#11|Cmaj7#11|Em9|Em9|F#m7|F#m7|Gmaj7|Gmaj7|G#m7b5|A7sus4",
          "落ちた": "Em9|Em9|A7sus4|A7sus4|Em9|Em9|A7sus4|A7sus4", "もうない": RISE + "|Gmaj7|A6|D/F#|B7/D#|Em9|A13|Dadd9|Dadd9|" + RISE + "|Gmaj7|A6|F#m7|Bm9|Em9|A13|Dadd9|Dadd9", "おじぎ": "Gmaj7|A6|D/F#|Bm9|Em9|A7sus4|Dadd9|Dadd9|Gmaj7|A7sus4|Dadd9|Dadd9"})
# ============ 歌（「~」＝前の小節の音をのばす。助詞の は・へ は わ・え） ============
SING = {
    "幕": " | ".join(["r4"] * 16),
    "六本の糸": "r.5 F#4く.5 B4び.5 B4の.5 D5い1 C#5と.5 B4わ.5 | r.5 A4う.5 A4な.5 A4ず.5 C#5く1 B4い.5 A4と.5 | r1 B4ち.5 B4が.5 D5う1 D5と.5 E5い.5 | D5う1 r.5 A4く.5 B4び.5 A4わ.5 F#4な.5 F#4い.5 | "
        "r.5 F#4せ.5 G4な.5 B4か.5 B4の.5 D5い.5 C#5と.5 B4わ.5 | r.5 B4お.5 B4じ.5 B4ぎ.5 D5の1 C#5い.5 B4と.5 | r1 B4だ.5 B4れ.5 D5に1 D5も.5 F#5か.5 | E5お1 r.5 C#5を.5 E5み.5 C#5せ.5 A4な.5 A4い.5 | "
        "r.5 F#4み.5 B4ぎ.5 B4て.5 B4の.5 D5い.5 C#5と.5 B4わ.5 | r.5 A4さ.5 C#5よ.5 C#5な.5 C#5ら.5 E5の.5 C#5い.5 A4と.5 | r1 B4だ.5 B4れ.5 D5に1 D5ふ.5 E5る.5 | D5の.5 A4か.5 A4も.5 r.5 F#5し.5 E5ら.5 D5な.5 A4い.5 | "
        "r.5 G4ひ.5 B4ざ.5 B4の.5 E5い1 D5と.5 B4わ.5 | r.5 F#5お.5 B4ど.5 F#5る.5 B4い1 F#5と1 | r1 E5こ.5 D5ろ.5 C5ぶ1 B4こ.5 C5と.5 | E5も1 r.5 D5ゆ.5 D5る.5 E5さ.5 D5れ.5 B4な.5 | "
        "B4い1 r.5 D5く.5 D5ち.5 D5の.5 F#5い.5 E5と.5 | C#5わ.5 r.5 C#5わ.5 C#5ら.5 E5う1 C#5い.5 A4と.5 | r.5 B4な.5 D5き.5 D5た.5 F#5い1 E5よ.5 D5る.5 | E5ほ.5 F#5ど.5 r.5 D5お.5 D5お.5 F#5き.5 D5く.5 E5わ.5 | "
        "D5ら.5 B4う1 r1 B4む.5 B4ね.5 B4の.5 | C#5い.5 C#5と.5 E5だ.5 C#5け1 r.5 C#5き.5 C#5い.5 | D5て.5 D5も.5 r.5 B4あ.5 D5な.5 D5た.5 F#5わ1 | r.5 E5め.5 C#5を.5 A#4ふ.5 C#5せ.5 F#4た1.5",
    "ぷつん": "r.5 B4は.5 B4く.5 D5しゅ1 B4の.5 F#5な1 | E5か.5 C#5で1.5 r.5 A4ひ.5 B4と.5 C#5つ.5 | D5き1 C#5れ.5 F#4た2 r.5 | r3 B4は.5 B4じ.5 | D5め1 B4て.5 G5く1 F#5び.5 E5を1 | r.5 D5よ.5 F#5こ.5 D5に1 F#5ふ.5 D5る.5 F#5よ.5 | ~2.5 r1.5 | r3 F#4あ.5 B4と.5",
    "あと五本": "F#5ご1.5 D5ほ.5 D5ん.5 r.5 B4き.5 C#5れ.5 | C#5た.5 E5ら2 r.5 G4わ.5 C#5た.5 | D5し.5 D5わ1 A4ど.5 F#5こ1 F#5え.5 E5ゆ.5 | D5く2 r1 F#4あ.5 B4と.5 | F#5ご1.5 D5ほ.5 D5ん.5 r.5 B4き.5 C#5れ.5 | C#5た.5 E5ら2 r.5 A4こ.5 C#5の.5 | D5て.5 D5を1 B4ひ.5 G5ら1 G5く.5 F#5だ.5 | E5ろ.5 C#5お1.5 r1 F#4む.5 F#4す.5 | "
        "B4ば.5 B4れ.5 D5た1 r.5 B4ゆ.5 D5め.5 F#5の.5 | E5な.5 E5か.5 C#5で1 r.5 A4お.5 A4ど.5 C#5ら.5 | D5さ.5 D5れ.5 F#5て1 F#5い.5 F#5た.5 E5ん.5 D5じゃ.5 | D#5な.5 F#5い2 r.5 B4ゆ.5 B4れ.5 | G5る1 B4ゆ.5 B4れ.5 G5る1 E5か.5 F#5げ.5 | E5が1.5 r.5 C#5さ.5 C#5き.5 C#5に.5 F#4あ.5 | D5る.5 D5き.5 D5だ.5 F#5す2.5 | ~1 r3",
    "うなずかない": " | ".join(["r4"] * 8),
    "背中と右手": "r.5 F#4せ.5 B4な.5 B4か.5 B4の.5 D5い.5 D5と.5 C#5が.5 | C#5き.5 C#5れ.5 A4た.5 C#5よ.5 E5る1.5 r.5 | r.5 B4う.5 B4ま.5 B4れ.5 D5て.5 D5は.5 D5じ.5 E5め.5 | D5て.5 D5う.5 F#5え.5 F#5を.5 E5み.5 D5た1.5 | r1.5 B4あ.5 B4な.5 B4た.5 E5の.5 E5し.5 | D5ろ.5 D5い.5 r.5 B4ゆ.5 D5び.5 F#5が1 E5み.5 | E5え.5 B4た2 r1.5 | r4 | "
        "r.5 F#4み.5 B4ぎ.5 B4て.5 B4の.5 D5い.5 D5と.5 C#5が.5 | C#5き.5 C#5れ.5 A4た.5 C#5あ.5 E5さ1.5 r.5 | r.5 B4の.5 B4ば.5 B4し.5 D5た.5 D5ゆ.5 F#5び.5 E5で.5 | D5ほ.5 D5お.5 A4に.5 D5ふ.5 F#5れ.5 D5た1.5 | r1.5 B4し.5 B4ら.5 E5な.5 E5い.5 G5な.5 | F#5み.5 F#5だ.5 D5で.5 r.5 B4ぬ.5 D5れ.5 C#5て.5 B4い.5 | D5た2.5 r1.5 | r4",
    "幕のうしろ": "r.5 B4ま.5 B4く.5 D5の1 B4う.5 F#5し1 | E5ろ.5 C#5で1.5 r.5 A4い.5 B4き.5 C#5を.5 | D5こ1 C#5ろ.5 F#4す2 r.5 | r3 B4あ.5 B4な.5 | D5た1 B4の.5 G5か1 F#5た.5 E5が1 | r.5 D5ふ.5 F#5る.5 D5え1 F#5て.5 D5い.5 F#5た.5 | ~2.5 r1.5 | r3 F#4あ.5 B4と.5",
    "あと三本": "F#5さ1 F#5ん.5 D5ぼ.5 D5ん.5 r.5 B4き.5 C#5れ.5 | C#5た.5 E5ら2 r.5 G4あ.5 C#5な.5 | D5た.5 D5わ1 A4ど.5 F#5こ1 F#5え.5 E5か.5 | D5え.5 D5る1.5 r1 F#4あ.5 B4と.5 | F#5さ1 F#5ん.5 D5ぼ.5 D5ん.5 r.5 B4き.5 C#5れ.5 | C#5た.5 E5ら2 r.5 A4ぶ.5 C#5た.5 | D5い.5 D5わ1 B4お.5 G5わ1 G5る.5 F#5だ.5 | E5ろ.5 C#5お1.5 r1 F#4む.5 F#4す.5 | "
        "B4ば.5 B4れ.5 D5た1 r.5 B4い.5 D5と.5 F#5の.5 | E5は.5 E5し.5 C#5で1 r.5 A4し.5 A4が.5 C#5み.5 | D5つ.5 D5い.5 F#5て1 F#5い.5 F#5た.5 E5の.5 D5わ.5 | D#5だ.5 F#5れ2 r.5 B4ゆ.5 B4れ.5 | G5る1 B4ゆ.5 B4れ.5 G5る1 E5い.5 F#5と.5 | E5の1.5 r.5 C#5さ.5 C#5き.5 C#5で.5 F#4て.5 | D5が.5 D5ふ.5 D5る.5 F#5え1 F#5る1.5 | ~1 r3",
    "ひとり舞台": " | ".join(["r4"] * 16),
    "ひざと口": "r.5 B4ひ.5 B4ざ.5 D5の.5 D5い1 B4と.5 A4を.5 | r.5 A4じ.5 A4ぶ.5 B4ん.5 D5で1 A4き1 | G4る2 r.5 G4た.5 B4お.5 B4れ.5 | D5る.5 B4ま.5 A4え.5 F#4に1 r.5 F#4あ.5 B4し.5 | D5を1 B4だ.5 D5し.5 F#5た2 | ~1 r3 | r4 | r4 | "
        "r.5 B4く.5 B4ち.5 D5の.5 D5い1 B4と.5 A4を.5 | r.5 A4じ.5 A4ぶ.5 B4ん.5 D5で1 F#5き1 | E5る2 r.5 B4は.5 D5じ.5 D5め.5 | D5て.5 B4で.5 D5た1 r.5 F#5こ.5 E5え.5 D5で.5 | r1 E5あ.5 E5な.5 E5た.5 F#5の1 r.5 | G5な1 F#5を.5 E5よ1 E5ん.5 B4だ1 | ~2 r2 | r4",
    "最後の糸": "r.5 E4あ.5 G4と.5 B4ひ1 B4と.5 A4つ1 | r1 G4む.5 B4ね.5 D5の.5 B4い1 B4と.5 | ~1 r1 E4こ.5 G4れ.5 B4を.5 E5き.5 | D5れ.5 B4ば1 r.5 B4た.5 C5だ.5 B4の.5 G4き.5 | G4に.5 F#4も.5 E4ど.5 E4る2.5 | r4 | "
        "r.5 C#5あ.5 C#5な.5 C#5た.5 E5わ1 C#5く.5 A4び.5 | A4を1 r.5 C#5よ.5 E5こ.5 C#5に.5 A4ふ.5 F#4る.5 | r.5 B4わ.5 B4た.5 B4し.5 D5わ1 F#5く.5 E5び.5 | D5を1 r.5 D5た.5 G5て1 F#5に1 | F#5ふ1 F#5る3 | r4",
    "落ちた": "r4 | r.5 E4ど.5 G4さ.5 B4り.5 A4と1 r1 | r.5 D5お.5 E5ち.5 D5た1.5 r1 | r4 | r.5 E5お.5 E5ち.5 E5た.5 D5の1 B4わ1 | r.5 B4あ.5 D5な.5 D5た.5 E5の1 r1 | G5て3 r1 | r3 D5も.5 D5お.5",
    "もうない": "F#5な1 F#5い.5 r.5 D5も.5 D5お.5 F#5な1 | F#5い1 r.5 D#5い.5 F#5と.5 A5わ1 F#5ど.5 | G5こ.5 F#5に.5 E5も1 r.5 B4な.5 E5い1 | ~1 r2 D5も.5 D5お.5 | F#5な1 F#5い.5 r.5 D5も.5 D5お.5 G5な1 | F#5い1 r.5 D5ゆ.5 D5び.5 F#5わ1 F#5そ.5 | E5ら.5 D5を.5 E5つ1 r.5 E5か.5 G5む1 | ~1 r2 F#4い.5 F#4と.5 | "
        "B4に1 r.5 B4も.5 D5た.5 D5れ.5 F#5て1 | r.5 A4た.5 C#5ち.5 E5つ1 E5く.5 C#5し.5 A4た.5 | D5の.5 A4わ.5 r.5 A5あ1 F#5な.5 F#5た1 | ~1.5 r1.5 B4こ.5 B4ん.5 | G5ど1 F#5わ.5 B4わ.5 G5た1 F#5し.5 E5が.5 | r.5 E5て.5 F#5を1 C#5の.5 E5ば1 D5す.5 | ~2 r2 | r3 D5も.5 D5お.5 | "
        "F#5い1 F#5い.5 r.5 D5も.5 D5お.5 F#5い1 | F#5い1 r.5 D#5ふ.5 F#5る.5 A5え1 F#5る.5 | G5あ.5 F#5し.5 E5の1 r.5 B4ま.5 E5ま1 | C#5で1 r2 D5も.5 D5お.5 | F#5い1 F#5い.5 r.5 D5も.5 D5お.5 G5い1 | F#5い1 r.5 D5は.5 D5く.5 F#5しゅ1 F#5の.5 | E5な.5 D5い.5 r.5 E5あ.5 E5さ.5 G5え.5 D5ゆ.5 E5こ.5 | G5お2 r1 F#4む.5 F#4ね.5 | "
        "B4の.5 B4い.5 D5と.5 F#5が1 r.5 B4な.5 D5ん.5 | E5の.5 C#5い.5 C#5と.5 A4か.5 r.5 A4き.5 C#5れ.5 E5た.5 | F#5い1 E5ま.5 C#5な.5 E5ら1 A4わ.5 C#5か.5 | D5る2 r.5 D5あ.5 D5な.5 D5た.5 | G5が1 F#5わ.5 E5た.5 F#5し1 B4に1 | r.5 C#5つ.5 E5な.5 F#5が.5 E5れ.5 C#5て.5 E5い.5 F#5た.5 | A5い1 F#5と3 | ~2 r2",
    "おじぎ": "r2 B4ゆ.5 B4れ.5 D5る1 | r1 C#5ゆ.5 C#5れ.5 E5る2 | r.5 D5か.5 D5げ.5 F#5が1 D5ふ.5 D5た.5 B4つ.5 | r2 B4お.5 B4な.5 D5じ1 | r.5 B4い.5 D5き.5 E5で1 r.5 B4お.5 D5じ.5 | E5ぎ.5 D5を1 r.5 A4し.5 D5た1.5 | ~2 r2 | r4 | r4 | r4 | r4 | r4"}
NOTES = k.sung(SING); k.lead(NOTES)
KEY = {11, 1, 2, 4, 6, 7, 9}      # ロ短調＝ニ長調の7つの音
# ============ 道具 ============
def dr(st, b, v=1.0, **K): s.dr(st, b, v=v, **K)
SH = {"Bm9": "x-2-4-2-3-2", "A#dim7": "x-1-2-0-2-0", "D/A": "x-0-0-2-3-2", "G#m7b5": "4-x-4-4-3-x", "Gmaj7": "3-2-0-0-0-2", "F#m7": "2-4-2-2-2-2", "Em9": "0-2-0-0-0-0", "F#7b9": "2-4-2-3-2-3", "F#7sus4": "2-4-2-4-2-2", "A6": "x-0-2-2-2-2", "D/F#": "2-0-0-2-3-2", "B7/D#": "x-6-4-4-4-x", "A7sus4": "x-0-2-0-3-0", "Cmaj7#11": "x-3-2-0-0-2", "Bm7": "x-2-4-2-3-2", "D#dim7": "x-x-1-2-1-2", "Dadd9": "x-0-0-2-3-0", "A13": "x-0-5-6-7-x", "Gadd9": "3-x-0-2-0-3"}
PW = {"Bm9": "x-2-4-4-3-x", "A#dim7": "x-1-2-0-2-x", "D/A": "5-x-4-2-3-x", "G#m7b5": "4-x-4-4-3-x", "Gmaj7": "3-5-5-4-x-x", "F#m7": "2-4-2-2-x-x", "Em9": "0-2-2-0-x-x", "F#7b9": "2-4-2-3-x-x", "F#7sus4": "2-4-2-4-x-x", "A6": "5-x-4-6-5-x", "D/F#": "2-x-0-2-3-x", "B7/D#": "x-6-4-4-4-x", "A7sus4": "5-x-5-7-5-x", "Cmaj7#11": "x-3-2-4-x-x", "Bm7": "x-2-4-4-3-x", "D#dim7": "x-x-1-2-1-2", "Dadd9": "x-5-4-2-3-x", "A13": "5-x-5-6-x-x", "Gadd9": "3-x-0-2-3-x"}
gl, gr, ga, gb, cl, ld, ac, af = (s.gtr(n, 1700 + i) for i, n in enumerate(("gl", "gr", "ga", "gb", "cl", "ld", "ac", "af"))); RG = np.random.default_rng(178)
_c = k.comp
def comp_(st, b, pat, **K): K.setdefault("avoid", {"Gmaj7": (6,), "Cmaj7#11": (6, 11), "Em9": (7,)}.get(k.ch(b), ())); return _c(st, b, pat, **K)      # ギターの上のファ♯と、半音でとなり合うソを、鍵盤に弾かせない（ホ短調9では、反対に、ファ♯の方をぬく）
k.comp = comp_
def strum(g, b, pat, v, D=SH, sp=.010):
    """手を止めない8分のかき鳴らし。1回ごとに、鳴らす弦の数と強さを変える（強い所は6本、弱い所は細い方だけ）"""
    sh = D[k.ch(b)]; L = sorted(gl.fr(sh), reverse=True); I = [i for i, x in enumerate(pat) if x != "."]
    for n, i in enumerate(I):
        x = pat[i]; nx = I[n + 1] if n + 1 < len(I) else 16; only = L if x == "D" else L[:4] if x == "d" and RG.random() < .5 else L[-4:]; g.strum(b * 4 + i / 4, (nx - i) / 4 * .97, sh, "D" if x in "Dd" else "U", v * {"D": 1.10, "d": .86, "u": .72}[x] + RG.normal(0, 2), sp, only=only)
def lick(g, b, t, v=92, lo=1, hi=3, near=9, q0=0.0):
    """音:長さ。^ 全音チョーキング（上げたまま）、/ 下からすべって入る"""
    q = b * 4 + q0
    for w in t.split():
        n, d = w.split(":"); d = float(d); m = n.rstrip("^/")
        if m != "r":
            p = n2m(m); st, f = min(((x, p - GT.TU[x]) for x in range(lo, hi + 1) if 0 <= p - GT.TU[x] <= 22), key=lambda y: abs(y[1] - near)); near = .6 * near + .4 * f; a = v + (6 if q % 1 < .01 else 0) + RG.normal(0, 2)
            if "/" in n: g.note(q, .09, st, f - 2, v - 14); g.note(q + .09, d * .98 - .09, st, f, a)
            elif "^" in n: g.note(q, d * .98, st, f - 2, v + 3, 2, .11)
            else: g.note(q, d * .98, st, f, a)
        q += d
def arp(g, b, order, v):
    f = gl.fr(SH[k.ch(b)]); on = sorted(f, reverse=True); up = on[-4:]
    for i, x in enumerate(order):
        if x != ".": st = on[0] if x == "0" else up[(int(x) - 1) % len(up)]; g.note(b * 4 + i * .5, min(2.2, 4 - i * .5), st, f[st], v + (8 if i % 4 == 0 else 0) + RG.normal(0, 3))
def notes(st, b, t, v, oct=0):
    q = b * 4.0
    for w in t.split():
        n, d = w.split(":"); d = float(d); m = n.rstrip("^/")
        if m != "r": s.add(st, q, d * .96, n2m(m) + oct, v + (6 if q % 1 < .01 else 0))
        q += d
HOLD = "O_______________"
Q7 = lambda c: {"A6": "A", "D/A": "D", "D/F#": "D", "A#dim7": "A#dim", "D#dim7": "D#dim", "B7/D#": "B7", "Cmaj7#11": "Cmaj7", "A13": "A7", "Gadd9": "G", "Dadd9": "D", "F#7b9": "F#7", "F#7sus4": "F#7", "A7sus4": "A7", "G#m7b5": "G#m7b5"}.get(c, c.replace("m9", "m7").replace("maj9", "maj7"))
def me(st, b, src, v, lo=57, hi=79, half=True, bars=2):
    """旭さんの曲1の弾き方（右手）。half＝1小節ぶんを2小節にのばして写す"""
    s.s1(st, b, src, [Q7(k.ch(b + e)) for e in range(bars)], KEY, "R", v, 0, lo, hi, half=half)
def lh(b, v, two=True, lo=28, d=1.8): s.add("pno", b * 4, d if two else 3.7, k.rt(k.ch(b), lo), v); two and s.add("pno", b * 4 + 2, d, k.rt(k.ch(b), lo) + 12, v - 8)
def hop(b, pat, v, lo=62, hi=78):
    """跳ぶシンセ: 声部の番号（0〜2）、^ 1オクターブ上、+ 2音の和音"""
    o = []
    for j, t in enumerate(pat.split()):
        if t == ".": o.append("."); continue
        T = sorted(k.voice(k.at(b * 4 + j * .25 + 1e-6), "hop", lo, hi, 3)); p = T[int(t[0]) % 3] + (12 if "^" in t else 0); o.append(songvoc.nm(p) + ("," + songvoc.nm(T[(int(t[0]) + 1) % 3] + (12 if "^" in t else 0)) if "+" in t else ""))
    s.six("oj", b, " ".join(o), v=v, d=.2, hi=hi - 2)
HP = ("0 0^ 0 . 1 1^ . 1 . 2 2^ . 0 0^ 0^ .", "0 0^ . 0 1 . 1^ 1 2+ . 2^+ . 2+ . 0 0^")
# ---- 糸を引く手（左）と、わたし（右）: 3・3・3・3・4 ----
RF = [(("B4:.5 D5:.5 F#5:.5 r:1.5 C#5:.5 C#5:.5", "E5:.5 r:1.5 A#4:1 C#5:.5 E5:.5"), ("r:1.5 F#5:.5 D5:.5 B4:.5 r:1", "r:.5 G5:.5 E5:.5 C#5:.5 C#5:1 E5:.5 G5:.5")),
      (("A4:.5 D5:.5 F#5:.5 r:1.5 D5:.5 D5:.5", "F#5:.5 r:1.5 B4:1 D5:.5 F#5:.5"), ("r:1.5 F#5:.5 D5:.5 A4:.5 r:1", "r:.5 F#5:.5 D5:.5 B4:.5 D5:1 F#5:.5 B5:.5")),
      (("B4:.5 D5:.5 F#5:.5 r:1.5 C#5:.5 C#5:.5", "E5:.5 r:1.5 A4:1 C#5:.5 E5:.5"), ("r:1.5 F#5:.5 D5:.5 B4:.5 r:1", "r:.5 A5:.5 E5:.5 C#5:.5 C#5:1 E5:.5 A5:.5")),
      (("B4:.5 E5:.5 G5:.5 r:1.5 C#5:.5 C#5:.5", "E5:.5 r:1.5 A#4:1 C#5:.5 E5:.5"), ("r:1.5 G5:.5 E5:.5 B4:.5 r:1", "r:.5 G5:.5 E5:.5 C#5:.5 C#5:1 E5:.5 G5:.5"))]
def pull(b, j, L=None, R=None, v=100, pn=0):
    """2小節ぶんの、引く・動く。L・R は、鳴らすギター（いれかえると、わたしが先）"""
    for e in (0, 1):
        L and lick(L, b + e, RF[j][0][e], v); R and lick(R, b + e, RF[j][1][e], v - 2)
        if pn: L and notes("pno", b + e, RF[j][0][e], pn, -12); R and notes("pno", b + e, RF[j][1][e], pn, 0)
HIT = (("D.....D.....D...", "..D.....D...D.d."), ("O.....O.....O...", "..O.....O...O.O."))      # 3・3・3・3・4 の頭で、全員が打つ
def push(b, j, v=1.0, bass=104, tail=False):
    """2小節ぶんの、全員の打ち"""
    for e in (0, 1):
        strum(gl, b + e, HIT[0][e] if not (tail and e) else "..D.....D.......", 94 * v); strum(gr, b + e, HIT[0][e] if not (tail and e) else "..D.....D.......", 98 * v, PW); strum(ac, b + e, ("D.d.d.d.D.d.d.du", "D.d.d.d.D.d.d.du")[e] if not (tail and e) else "D.d.d.d.D.......", 80 * v)
        k.bl("bs", b + e, ("r-----r-----r---", "..r-----r---r-i-")[e] if not (tail and e) else "..r-----r-......", bass)
        dr("kt", b + e, K=("o.....o.....o...", "..o.....o...o...")[e] if not (tail and e) else "..o.....O.......", S=("....o.......o...", "....o.......o..-")[e] if not (tail and e) else "....o...O.......", H="x.x.x.x.x.x.x.x." if not (tail and e) else "x.x.x.x.........", v=v); dr("k2", b + e, K=("o.....o.....o...", "..o.....o...o...")[e] if not (tail and e) else "..o.....O.......", S="....o.......o..." if not (tail and e) else "....o...O.......", v=.8 * v)
        k.comp("og", b + e, HOLD if not (tail and e) else "O_________......", v=66 * v, n=3, lo=55, hi=70)
    s.add("sub", b * 4, 3.9, k.rt(k.ch(b), 26), 78); s.add("sub", b * 4 + 4.5, 3.2 if not tail else 1.6, k.rt(k.ch(b + 1), 26), 78)
# ============ 1. 幕（左が引く → 右が動く → 全員） ============
B = AT["幕"]
for j in range(2): pull(B + j * 2, j, ga, gb, 96 + j * 4); [s.add("hb", (B + j * 2) * 4 + t, .9, 36, 84 + j * 10) for t in (0, 3, 6)] if j else None
k.comp("og", B + 2, HOLD, v=48, n=3, lo=55, hi=70); k.comp("og", B + 3, HOLD, v=56, n=3, lo=55, hi=70); s.dr("kt", B + 3, T3="........o.o.....", T4="............oo..", S="..............oo", v=.9)
for j in range(4): b = B + 4 + j * 2; pull(b, j, cl, ld, 104, 84); push(b, j, 1.0 + j * .02, 104 + j, tail=j == 3); me("pno", b, (13, 14, 15, 18)[j], .5, 60, 79)
s.hit("kt", (B + 4) * 4, "C1", 112); s.hit("kt", (B + 8) * 4, "C2", 100); lick(ld, B + 11, "r:2.5 C#5:.5 E5:.5 G5:.5", 98)
def walk(b, i, v=1.0, h=0):
    """人形の歩き方: 横棒と、とじたハイハット。2小節で1まわり"""
    dr("kt", b, K=("o.......o.o.....", "o.......o.....o.")[i % 2], SS="....x.......x...", H="x.x.x.x.x.x.x.x." if h == 0 else "x.xxx.x.x.xxx.x.", v=.74 * v); k.bl("bs", b, ("r-----r-..r-r---", "r-----r-..r-5-i-")[i % 2], 90 * v, gate=.94)
for i in range(4): b = B + 12 + i; walk(b, i, .96); arp(ga, b, ("03423243", "0342.342")[i % 2], 84); lh(b, 74); s.dr("kt", b, S="............o.oo" if i == 3 else "................", v=.7)
me("pno", B + 12, 9, .74); me("pno", B + 14, 10, .74)
# ============ 2. 六本の糸（1本ずつ数える。右のギターが、その糸の動きをまねる） ============
B = AT["六本の糸"]; MOVE = ["F#5:.5 D5:.5 r:.5 F#5:.5 D5:.5", "F#5:.5 E5:.5 D5:.5 A4:1", "E5:.5 F#5:.5 E5:.5 F#5:.5 D5:.5", "A4:.5 E5:.5 A4:.5 E5:1", "F#5:.25 D5:.25 F#5:.25 D5:.25 F#5:.25 D5:.25 A4:1"]      # うなずく・おじぎ・手をふる・おどる・わらう
for i in range(24):
    b = B + i; L = i // 4; q = i % 4
    if L < 5: walk(b, i, .94 + L * .03, 0 if L < 2 else 1); arp(ga, b, ("03423243", "0342.342", "03423243", "04323.43")[q], 78 + L * 2); lh(b, 70 + L * 2)
    if 2 <= L < 5: strum(ac, b, ("D...d.d.D.d.d.du", "D...d.d.D.D.d.du")[i % 2], 74 + L * 2)
    if L in (3, 4): k.comp("og", b, HOLD, v=50 + L * 2, n=3, lo=55, hi=70)
    if q == 3 and L < 5: lick(gb, b, MOVE[L], 92, q0=1.5 if L in (0, 1, 3) else 1.0)
for j, x in enumerate((11, 12, 13, 14, 15, 16, 17, 18, 9, 10)): me("pno", B + j * 2, x, .66 + j * .012)
for i in range(20, 24):      # 胸の糸だけ、何も動かない（ピアノ・オルガン・心臓）
    b = B + i; k.comp("og", b, HOLD, v=56 + (i - 20) * 3, n=3, lo=55, hi=70); k.comp("pno", b, ("O_______O_______", "O_______O___O___", "O_______O_______", "O_______........")[i - 20], v=72, reg="ss", n=4, lo=57, hi=74); s.add("pno", b * 4, 3.7, k.rt(k.ch(b), 28), 76); [s.add("hb", b * 4 + t, .9, 36, 90) for t in ((0, 2) if i < 23 else (0,))]
s.dr("kt", B + 20, C1="O...............", K="o...............", v=.7); s.dr("kt", B + 23, T3="..........o.o...", T4="..............oo", v=.84)
# ============ 3・7. サビ前 ============
def pre(B, two=False):
    for i in range(8):
        b = B + i; c = k.ch(b); u = 4 if two else 0
        if i in (0, 1, 2, 4, 5):
            arp(ga, b, ("03423243", "0342.342", "0342....", "", "03423243", "0342.342")[i], 84 + i * 2); strum(ac, b, "D...d.d.D.d.d.du" if i != 2 else "D...d.d.D.......", 80 + i * 2); k.bl("bs", b, ("r-----r-r---5-i-", "r-----r-r-R-5-i-", "r-------........", "", "r---r-r-R---5-i-", "r-r-r-r-r-R-r-i-")[i], 94 + i * 2 + u); i != 2 and me("pno", b, 13 + i, .8, 57, 79, False, 1); lh(b, 80, i != 2)
        if i in (0, 1, 4, 5): dr("kt", b, K=("o.......o.o.....", "o.......o.....o.", "", "", "o.....o.o.o.....", "o...o...o...o.o.")[i], S=("....x.......x...", "....x.......x..-", "", "", "....o.......o...", "....o..-....o.oo")[i] if not two else ("....o.......o...", "....o.......o..-", "", "", "....o.......o...", "....o..-....o.oo")[i], RD="x...x...x...x..." if i < 4 else "................", H="x.x.x.x.x.x.x.x." if i >= 4 else "................", v=.86 + i * .03)
        if two and i in (0, 1, 4, 5): strum(gl, b, "D.......D.......", 84 + i * 2)
        i != 3 and k.comp("og", b, HOLD if i not in (2, 7) else "O_______........", v=62 + i * 3 + u, n=3, lo=55, hi=70); i in (4, 5, 6) and k.comp("cho", b, HOLD, v=56 + i * 3, n=3, lo=57, hi=74)
    b = B + 2; s.dr("kt", b, K="o.......", S="....o...", v=.95); s.hit("kt", b * 4 + 2, "S", 104); s.hit("kt", b * 4 + 2, "K", 104); s.add("wire", b * 4 + 2, .5, n2m("B5"), 104)      # 「きれた」「ころす」で、バンドが止まる
    if not two: lick(ld, B + 2, "r:2.5 F#5/:.5 E5:.5 D5:.5", 92); lick(ld, B + 3, "B4:1 D5:.5 C#5^:1.5 r:1", 94)
    b = B + 3; s.add("pno", b * 4, 3.4, 30, 78); [s.add("pno", b * 4, 3.2, n2m(p), 66) for p in ("C#4", "E4", "A4")]; s.dr("kt", b, T3="........o...o...", T4="..........o...oo", v=.84); s.hit("kt", b * 4, "RD", 80)
    b = B + 6; strum(gl, b, "D...D...D.D.D.D.", 94); strum(gr, b, "D.......D...D...", 94, PW); k.bl("bs", b, "r-r-r-r-r-r-r-r-", 106); dr("kt", b, K="o...o...o...o...", S="o...o...o.o.o.oo", v=.94); lh(b, 92); k.comp("pno", b, "O___O___O_O_O_O_", v=88, reg="ss", n=4, lo=57, hi=76)
    b = B + 7; strum(gl, b, "D...............", 100); strum(ac, b, "D...............", 90); strum(gr, b, "D...............", 104, PW); s.add("bs", b * 4, 1.0, 30, 110); s.add("sub", b * 4, 1.0, 30, 90); [s.hit("kt", b * 4, x, v) for x, v in (("K", 118), ("S", 112), ("C2", 98))]; s.dr("kt", b, T2=".......o........", T3=".........o......", T4="..........o.....", S="........o..o....", v=.92)
    for st in ("gl", "gr", "ac"): k.cut(st, b * 4 + 1.0, b * 4 + 4)
pre(AT["ぷつん"])
# ============ 4・8・13. サビの形（2小節で1まわり。4小節目と8小節目の終わりだけ、変える） ============
KK = ("o.....o.o.o.....", "o.....o.o.....o.", "o.....o.o.o.....", "o.....o.o......."); SN = ("....o.......o...", "....o.......o..-", "....o.......o...", "....o..-o.o....."); SN8 = "....o..o.oo....."
SL = ("D.d.D.d.d.D.d.du", "D.d.d.D.d.d.D.du", "D.d.D.d.d.D.d.du", "D.d.D.d.d.d....."); WR = ("D.....D.d.d.....", "D.....D.D.......", "D.....D.d.d.....", "D.......D.......")
BS = ("r-r-r-r-r-r-R-r-", "r-r-r-r-r-R-r-i-", "r-r-r-r-r-r-R-r-", "r-r-r-r-R-r---.."); PN = ("O__O__O_O__O__O_", "O__O__O_..O_O___", "O__O__O_O__O__O_", "O__O__O_O_......")
def chorus(b0, n, lv=0, op=(), end=(), syn=(), crash=(0, 8), light=()):
    """op＝のばす和音に広げる小節、end＝型の終わり（休みを作る）小節、syn＝跳ぶシンセの入る小節、light＝音の種類をへらす小節"""
    for i in range(n):
        b = b0 + i; j = 3 if i in end else i % 2; v = lv * 3; O = i in op; T = i in light
        if not T: strum(gl, b, SL[j] if not O else ("D.d.d.dud.d.D.du", "D.d.d.D.d.d.D.du")[i % 2], 94 + v); strum(gr, b, WR[j] if not O else "D...............", 98 + v, PW)
        strum(ac, b, SL[j], 80 + v); k.bl("bs", b, BS[j] if not O else ("r---r-R-r---5-i-", "r---r-R-r-5-R-i-")[i % 2] if j != 3 else BS[3], 106 + v, gate=.95); s.add("sub", b * 4, 3.4 if j != 3 else 2.4, k.rt(k.ch(b), 26), 80)
        dr("kt", b, K=KK[j] if not O else ("o...o...o...o...", "o...o...o...o.o.")[i % 2], S=SN[j] if i % 8 != 7 or j != 3 else SN8, RD="................" if j == 3 else "x.x.x.x.x.x.x.x." if O or lv >= 2 else ("x...x...x...x...", "x...x...x...x.x.")[i % 2], H="x.x.x.x........." if j == 3 else "................", v=1.0 if not T else .8); s.dr("k2", b, K=KK[j], S=SN[j].replace("-", "."), v=.8 if not T else .5)
        k.comp("pno", b, PN[j] if not O else ("O_______O_______", "O_______O___O___")[i % 2], v=92 + v, reg="ss", n=4, lo=57, hi=76, gate=.88); lh(b, 94, j != 3)
        H_L = HOLD if j != 3 else "O_________......"; not T and k.comp("ss", b, H_L, v=80 + v, n=4, lo=57, hi=76); k.comp("og", b, H_L, v=74 + v, reg="ss", n=4, lo=57, hi=76); lv and not T and k.comp("cho", b, H_L, v=62 + v, reg="ss", n=4, lo=57, hi=76)
        O and arp(ga, b, ("03423243", "0342.342")[i % 2] if j != 3 else "0342....", 88 + v); i in syn and hop(b, HP[i % 2], 82 + v)
    for i in crash: s.hit("kt", (b0 + i) * 4, "C1" if i % 8 == 0 else "C2", 104 + lv * 4)
B = AT["あと五本"]; chorus(B, 15, 0, op=range(8, 12), end=(3, 7, 11), syn=(12, 13, 14), crash=(0, 4, 8, 12)); b = B + 15; strum(gl, b, "D...............", 96); strum(gr, b, "D...............", 98, PW); strum(ac, b, "D...............", 82); k.bl("bs", b, "r-------....r-i-", 106); [s.hit("kt", b * 4, x, v) for x, v in (("K", 114), ("S", 104), ("C1", 108))]; k.comp("pno", b, HOLD, v=92, reg="ss", n=4, lo=57, hi=76); lh(b, 92, False); s.dr("kt", b, T3="......o.o.......", T4="..........o.o.oo", S="..............oo", v=.9)
lick(ld, B + 3, "r:2 F#5/:.5 D5:.5 B4:1", 96); lick(ld, B + 7, "r:2 G5^:1 F#5:.5 E5:.5", 98); lick(ld, B + 11, "r:2.5 D#5/:.5 F#5:.5 A5:.5", 98); lick(ld, B + 15, "r:1 F#5/:.5 A5:.5 B5^:1.5 r:.5", 102)
# ============ 5. うなずかない（左が引いても、右は動かない） ============
B = AT["うなずかない"]
for i, (l, r) in enumerate((("B4:.5 D5:.5 F#5:.5 r:1.5 C#5:.5 C#5:.5", ""), ("E5:.5 r:3.5", "r:2 F#5/:.5 E5:.5 C#5:.5 E5:.5"), ("B4:.5 D5:.5 F#5:.5 r:1.5 A4:.5 A4:.5", "D5:1.5 r:2.5"), ("D5:.5 r:3.5", "r:.5 A5^:1.5 F#5:.5 D5:1 r:.5"),
                            ("B4:.5 E5:.5 G5:.5 r:2.5", "r:1.5 G5:1 F#5:.5 E5:1"), ("r:4", "F#5:1.5 E5:.5 C#5:1 A4:1"), ("r:4", "B4:.5 D5:.5 F#5:1 B5^:2"), ("r:4", "C#6:1 B5:.5 F#5:1 E5:.5 F#5:1"))):
    b = B + i; lick(cl, b, l, 104); notes("pno", b, l, 88, -12); r and lick(ld, b, r, 104)
    if i < 4:      # 返事が来るはずの所は、しん、とする
        strum(gl, b, ("D...........D...", "D.......D...D.d.")[i % 2], 98); strum(gr, b, ("D...........D...", "D.......D...D...")[i % 2], 100, PW); k.bl("bs", b, ("r-----......r---", "r---....r---r-i-")[i % 2], 106); dr("kt", b, K=("O...........o...", "o.......o...o...")[i % 2], S=("............o...", "............o..-")[i % 2], H=("x...........x.x.", "x.x.x.x.x.x.x.x.")[i % 2], v=1.0); dr("k2", b, K=("O...........o...", "o.......o...o...")[i % 2], v=.8)
        k.comp("og", b, ("O_____......O___", "O___....O_______")[i % 2], v=70, n=3, lo=55, hi=70)
    else:
        strum(gl, b, SL[i % 2] if i < 7 else "D.......D.......", 96); strum(gr, b, WR[i % 2] if i < 7 else "D.......D.......", 100, PW); strum(ac, b, SL[i % 2] if i < 7 else "D.......D.......", 82); k.bl("bs", b, BS[i % 2] if i < 7 else "r-----r-r-----..", 106); dr("kt", b, K=KK[i % 2], S=SN[i % 2] if i < 7 else "....o...o.o.oooo", RD="x...x...x...x..." if i < 7 else "................", v=1.0); dr("k2", b, K=KK[i % 2], S="....o.......o..." if i < 7 else "................", v=.8); k.comp("og", b, HOLD, v=72, n=3, lo=55, hi=70); k.comp("ss", b, HOLD, v=80, n=4, lo=57, hi=76); k.comp("pno", b, PN[i % 2] if i < 7 else "O_______O_______", v=90, reg="ss", n=4, lo=57, hi=76); lh(b, 92)
    s.add("sub", b * 4, 1.4 if i < 4 and i % 2 == 0 else 3.4, k.rt(k.ch(b), 26), 80)
s.hit("kt", (B + 4) * 4, "C1", 108); s.hit("kt", B * 4, "C2", 100)
# ============ 6. 背中と右手（だんだん、人の歩き方になる） ============
B = AT["背中と右手"]
for i in range(16):
    b = B + i; h = i >= 8; rest = i in (7, 15)
    if i == 15: continue
    dr("kt", b, K=("o.....o.o.......", "o.....o.o...o...")[i % 2], S=("....o.......o...", "....o.......o..-")[i % 2] if h else "................", SS="................" if h else "....x.......x...", H="x.x.x.x.x.x.x.x.", v=.82 + h * .08); k.bl("bs", b, ("r-----r-r-r-5-i-", "r-----r-r-R-r-i-")[i % 2], 98 + h * 4, gate=.94); lh(b, 78 + h * 4)
    arp(ga, b, ("03423243", "0342.342")[i % 2], 82 + h * 2); strum(ac, b, ("D.d.d.d.D.d.d.du", "D.d.d.d.D.D.d.du")[i % 2], 76 + h * 4); h and strum(gl, b, ("D...d...D.d.d...", "D...d...D...d.d.")[i % 2], 84); k.comp("og", b, HOLD, v=54 + h * 8, n=3, lo=55, hi=70)
for j, x in enumerate((5, 6, 2, 23, 7, 8, 9)): me("pno", B + j * 2, x, .72 + j * .015)
lick(gb, B + 6, "r:2.5 E5:.5 F#5:.5 G5:.5", 92); lick(gb, B + 7, "F#5:1 E5:.5 C#5:.5 B4:1 C#5:.5 E5:.5", 94)      # 天井を見上げる
b = B + 15; k.comp("pno", b, "O_______O_______", v=84, reg="ss", n=4, lo=57, hi=76); lh(b, 86); k.comp("og", b, HOLD, v=66, n=3, lo=55, hi=70); s.dr("kt", b, K="o.......o.......", T3="........o.o.....", T4="............oo..", S="..............oo", v=.86); k.bl("bs", b, "r-------r---....", 100); lick(gb, b, "r:.5 C#5:.5 E5:.5 G5:1 E5:.5 C#5:1", 94)
pre(AT["幕のうしろ"], True)
# ============ 8. あと三本 ============
B = AT["あと三本"]; chorus(B, 15, 1, op=range(8, 12), end=(3, 7, 11), syn=(0, 1, 2, 4, 5, 6, 12, 13, 14), crash=(0, 4, 8, 12)); b = B + 15; strum(gl, b, "D.D.D.D.D.D.D.D.", 98); strum(gr, b, "D...D...D...D...", 100, PW); strum(ac, b, "D.D.D.D.D.D.D.D.", 84); k.bl("bs", b, "r-r-r-r-R-R-r-i-", 108); dr("kt", b, K="o...o...o...o...", S="....o...o.o.oooo", RD="x.x.x.x.........", v=1.0); k.comp("pno", b, "O_O_O_O_O_O_O_O_", v=92, reg="ss", n=4, lo=57, hi=76); lh(b, 94); k.comp("og", b, HOLD, v=78, reg="ss", n=4, lo=57, hi=76)
lick(ld, B + 3, "r:2 F#5/:.5 A5:.5 F#5:1", 98); lick(ld, B + 7, "r:2 E5:.5 G5:.5 A#5:.5 C#6:.5", 100); lick(ld, B + 11, "r:2.5 F#5/:.5 A5:.5 B5:.5", 100); lick(ld, B + 15, "r:1 D5:.5 F#5:.5 B5^:2", 104)
for i in (0, 1, 2, 4, 5, 6): s.mel("bell", B + i, "%s:4" % songvoc.nm(max(k.voice(k.ch(B + i), "bell", 81, 95, 2))), v=72, metric=False)
# ============ 9. ひとり舞台（右のギターが、ひとりで弾く。うしろ半分は、右が先・左があと） ============
B = AT["ひとり舞台"]
for i in range(8):
    b = B + i; j = i % 2; last = i == 7; strum(gl, b, SL[j] if not last else "D.......D.......", 92); strum(ac, b, SL[j] if not last else "D.......D.......", 82); k.bl("bs", b, ("r---r-R-r---5-i-", "r---r-R-r-5-R-i-")[j] if not last else "r-------r-------", 106); s.add("sub", b * 4, 3.4, k.rt(k.ch(b), 26), 78); dr("kt", b, K=("o.....o.o.......", "o.....o.o...o...")[j], S="....o.......o..." if not last else "....o...o.o.oooo", RD="x.x.x.x.x.x.x.x." if not last else "................", v=.98); dr("k2", b, K=("o.....o.o.......", "o.....o.o...o...")[j], S="....o.......o..." if not last else "................", v=.8)
    k.comp("pno", b, ("O_______O___O___", "O_______O_O_O___")[j], v=88, reg="ss", n=4, lo=57, hi=76); lh(b, 90); k.comp("og", b, HOLD, v=74, reg="ss", n=4, lo=57, hi=76); k.comp("ss", b, HOLD, v=78, n=4, lo=57, hi=76)
for i, t in enumerate(("r:.5 B4:.5 E5:.5 G5:.5 F#5:1.5 E5:.5", "C#5:1 E5:.5 A5^:1.5 F#5:.5 E5:.5", "D5:1 B4:.5 D5:.5 F#5:.5 A5:.5 B5:1", "C#6:1.5 A5:.5 E5:1 C#5:.5 E5:.5", "G5:.5 F#5:.5 E5:.5 B4:.5 E5:.5 G5:.5 B5^:1", "A5:1 F#5:.5 E5:.5 C#5:.5 E5:.5 F#5:1", "B5:.5 F#5:.5 D5:.5 F#5:.5 B5:.5 C#6:.5 D6:1", "C#6:1 A#5:.5 G5:.5 E5:.5 C#5:.5 A#4:1")): lick(ld, B + i, t, 106)
for j in range(4): b = B + 8 + j * 2; pull(b, j, ld, cl, 106, 90); push(b, j, 1.04, 108, tail=j == 3); k.comp("ss", b, HOLD, v=80, n=4, lo=57, hi=76); k.comp("ss", b + 1, HOLD if j < 3 else "O_________......", v=80, n=4, lo=57, hi=76); [hop(b + e, HP[e], 80) for e in (0, 1) if not (j == 3 and e)]
s.hit("kt", B * 4, "C1", 112); s.hit("kt", (B + 8) * 4, "C1", 110); s.hit("kt", (B + 12) * 4, "C2", 102)
# ============ 10. ひざと口（電気の音が消えて、ピアノ・アコギ・声だけ。自分で切る） ============
B = AT["ひざと口"]; FG = ("0.4.3.2.4.3.2.3.", "0.4.3.2.3.4.2.3.")
def finger(b, order, v):
    f = gl.fr(SH[k.ch(b)]); on = sorted(f, reverse=True); up = on[-4:]
    for i, x in enumerate(order):
        if x != ".": st = on[0] if x == "0" else up[(int(x) - 1) % len(up)]; af.note(b * 4 + i * .25, min(2.4, 4 - i * .25), st, f[st], v + (9 if x == "0" else 0) + RG.normal(0, 3))
for i in range(16):
    b = B + i; w = min(i, 8); stop = i in (3, 11)
    if i < 15: finger(b, FG[i % 2] if not stop else "0.4.3.2.........", 74 + w); s.add("pno", b * 4, 3.7, k.rt(k.ch(b), 28), 66 + w); k.comp("pno", b, ("O_____O_O_______", "O_____O_........")[i % 2] if not stop else "O_______........", v=62 + w, reg="ss", n=3, lo=57, hi=74)
    if i >= 8 and i < 15: k.comp("cho", b, HOLD, v=52 + i, n=3, lo=57, hi=74); k.bl("bs", b, ("r-------r---5---", "r-------r-----5-")[i % 2] if not stop else "r-------........", 86 + i, gate=.96)
    if i in (4, 5, 6) or 8 <= i < 15 and not stop: dr("kt", b, K=("o.......o.......", "o.......o.....o.")[i % 2], SS="....x.......x...", RD="x...x...x...x..." if i >= 8 else "................", v=.66 + (i >= 8) * .1)
for i in (3, 11): s.add("wire", (B + i - 1) * 4 + (0 if i == 3 else 0), .5, n2m("B5"), 92)      # 自分で切る音
lick(gb, B + 5, "r:1.5 F#5:.5 E5:.5 D5:.5 A4:1", 88); lick(gb, B + 6, "B4:1 D5:.5 E5:1 G5:.5 F#5:1", 90); lick(gb, B + 7, "E5:1.5 C#5:.5 B4:2", 88); lick(gb, B + 14, "r:2 F#5:.5 E5:.5 C#5:1", 88); b = B + 15; k.comp("pno", b, HOLD, v=62, reg="ss", n=3, lo=57, hi=74); s.add("pno", b * 4, 3.7, 30, 66)
# ============ 11. 最後の糸（ピアノと心臓だけ → せり上がる → 切れる） ============
B = AT["最後の糸"]
for i in range(11):
    b = B + i; c = k.ch(b)
    if i == 5: s.add("hb", b * 4, .9, 36, 96); s.add("hb", b * 4 + 2, .9, 36, 100); s.add("pno", b * 4, 3.6, 40, 50); continue
    s.add("pno", b * 4, 3.7, k.rt(c, 28), 58 + i * 3); i >= 6 and s.add("pno", b * 4 + 2, 1.8, k.rt(c, 28) + 12, 60 + i * 3); k.comp("pno", b, ("O_______O_______", "O_______........", "O_______O_______", "O_______........", "O_______........", "", "O___O___O___O___", "O___O___O___O___", "O_O_O_O_O_O_O_O_", "O_O_O_O_O_O_O_O_", "O_O_O_O_O_O_O_O_")[i], v=56 + i * 4, reg="ss", n=4, lo=57, hi=76, gate=.92); [s.add("hb", b * 4 + t, .9, 36, 84 + i * 2) for t in (0, 2)] if i < 8 else None
    if i >= 6: k.comp("og", b, HOLD, v=46 + i * 4, n=3, lo=55, hi=70); k.comp("cho", b, HOLD, v=48 + i * 4, n=3, lo=57, hi=74); k.bl("bs", b, "r-------r-------" if i < 8 else "r-r-r-r-r-r-r-r-", 84 + i * 2)
    if i >= 8: strum(ac, b, "D.d.d.d.D.d.d.d.", 66 + i * 2); strum(gl, b, "D.D.D.D.D.D.D.D.", 58 + i * 4); s.dr("kt", b, K="o...o...o...o...", S="o.o.o.o.o.o.o.o." if i < 10 else "oooooooooooooooo", T4="o...o...o...o...", v=.5 + (i - 8) * .16)
b = B + 11; s.add("wire", b * 4, .6, n2m("B5"), 118); s.add("wire", b * 4, .6, n2m("B6"), 96); s.hit("kt", b * 4, "S", 100)      # ぷつん
for st in s.P:
    if st not in ("wire", "kt", "mel"): k.cut(st, b * 4 - .02, b * 4 + 4)
# ============ 12. 落ちた（どさり、と落ちる。あとは、ピアノの1音ずつ） ============
B = AT["落ちた"]; s.add("imp", B * 4, 3.0, 36, 112); s.hit("kt", B * 4, "T4", 104); s.hit("kt", B * 4, "K", 104); s.add("hb", B * 4, .9, 36, 110); s.add("pno", B * 4, 6.0, 28, 100); s.add("pno", B * 4, 6.0, 40, 84)
s.add("pno", (B + 1) * 4 + 3.0, 1.0, n2m("G4"), 54)
for i in (2, 3, 4, 5, 6): b = B + i; k.comp("pno", b, "O_______________", v=54 + i * 3, reg="ss", n=4, lo=57, hi=76, roll=.03); s.add("pno", b * 4, 3.7, k.rt(k.ch(b), 33), 56 + i * 3); [s.add("hb", b * 4 + t, .9, 36, 78 + i * 3) for t in (0, 2)]
for i in (4, 5, 6): b = B + i; finger(b, FG[i % 2], 70 + i * 2); k.comp("cho", b, HOLD, v=44 + i * 3, n=3, lo=57, hi=74)
b = B + 7; k.comp("pno", b, "O___O___O_O_O_O_", v=84, reg="ss", n=4, lo=57, hi=76); s.add("pno", b * 4, 3.7, 33, 86); k.comp("cho", b, HOLD, v=66, n=3, lo=57, hi=74); k.bl("bs", b, "r-------r-r-r-i-", 100); strum(ac, b, "D...D...D.D.D.D.", 84); strum(gl, b, "........D.D.D.D.", 90); s.dr("kt", b, T3="....o...o.......", T4="......o...o.....", S="............oooo", K="o...o...o...o...", v=.94)
# ============ 13. もうない（ニ長調。低い音が、半音ずつ上がる） ============
B = AT["もうない"]; chorus(B, 31, 2, op=range(8, 12), end=(3, 7, 11, 15, 19, 23, 27), syn=(0, 1, 2, 4, 5, 6, 12, 13, 14, 16, 17, 18, 20, 21, 22, 28, 29), crash=(0, 4, 8, 12, 16, 20, 24, 28), light=(24, 25, 26, 27))
b = B + 31; [strum(g, b, "D...............", v, D) for g, v, D in ((gl, 100, SH), (gr, 104, PW), (ac, 88, SH))]; s.add("bs", b * 4, 3.6, 38, 112); s.add("sub", b * 4, 3.6, 26, 88); [s.hit("kt", b * 4, x, v) for x, v in (("K", 118), ("S", 110), ("C1", 114), ("C2", 100))]; k.comp("pno", b, HOLD, v=98, reg="ss", n=4, lo=57, hi=76); lh(b, 98, False); k.comp("og", b, HOLD, v=82, reg="ss", n=4, lo=57, hi=76); k.comp("ss", b, HOLD, v=86, n=4, lo=57, hi=76)
for i, t in ((3, "r:1 A4:.5 C#5:.5 E5:.5 F#5:.5 r:1"), (7, "r:1 E5:.5 G5:.5 A#5:.5 C#6:.5 r:1"), (11, "r:2 D#5/:.5 F#5:.5 A5:1"), (15, "A5:1 F#5:.5 D5:.5 E5:.5 F#5:.5 r:1"), (19, "r:1 E5:.5 C#5:.5 E5:.5 A5:.5 r:1"), (23, "r:2 C#6:.5 A#5:.5 G5:1"), (27, "r:2 F#5:.5 A5:.5 B5:1"), (31, "A5:1 B5:.5 D6:2 r:.5")): lick(ld, B + i, t, 104)
for i, t in ((14, "r:2.5 D5:.5 F#5:.5 A5:.5"), (31, "D5:1 F#5:.5 A5:2 r:.5")): lick(cl, B + i, t, 100)      # 左が、あとからついてくる
for i in range(0, 31):
    if i not in (3, 7, 11, 15, 19, 23, 24, 25, 26, 27) and i % 2 == 0: s.mel("bell", B + i, "%s:4" % songvoc.nm(max(k.voice(k.ch(B + i), "bell", 81, 95, 2))), v=74, metric=False)
s.dr("kt", B + 27, T3="........o.o.....", T4="............o.oo", S="..............oo", v=.95)
# ============ 14. おじぎ（2本のギターが、はじめて、同時に動く） ============
B = AT["おじぎ"]
for i in range(11):
    b = B + i; c = k.ch(b); fin = i == 10
    if not fin: finger(b, FG[i % 2], 76 - i); s.add("pno", b * 4, 3.7, k.rt(c, 28), 70 - i); k.comp("pno", b, ("O_____O_O_______", "O_____O_........")[i % 2], v=64 - i, reg="ss", n=3, lo=57, hi=74); i < 8 and k.bl("bs", b, ("r-------r---5---", "r-------r---i---")[i % 2], 86 - i, gate=.96); i < 6 and dr("kt", b, K="o.......o.......", SS="....x.......x...", RD="x...x...x...x...", v=.68)
for i, (l, r) in {6: ("r:2 A4:.5 D5:.5 F#5:1", "r:2 F#4:.5 A4:.5 D5:1"), 7: ("r:.5 F#5:.5 D5:.5 A4:1 A4:.5 D5:.5 E5:.5", "r:.5 D5:.5 A4:.5 F#4:1 F#4:.5 A4:.5 B4:.5"), 8: ("F#5:1.5 D5:.5 B4:1 D5:1", "D5:1.5 B4:.5 F#4:1 A4:1"), 9: ("E5:1.5 D5:.5 A4:2", "A4:1.5 A4:.5 E4:2")}.items(): lick(ga, B + i, l, 90, near=5, hi=4); lick(gb, B + i, r, 88, near=5, hi=4)
b = B + 10; s.add("pno", b * 4, 7.6, 38, 72); s.add("pno", b * 4, 7.6, 26, 66); [s.add("pno", b * 4 + j * .04, 7.4, n2m(p), 62) for j, p in enumerate(("A3", "D4", "E4", "F#4", "A4"))]; ga.strum(b * 4, 7.4, "x-0-0-x-x-x", "D", 84, .03); gb.strum(b * 4, 7.4, "x-x-x-2-3-0", "D", 84, .03); ac.strum(b * 4, 7.4, "x-0-0-2-3-0", "D", 74, .03)      # 左が3本・右が3本で、1つの和音
for j, (q, d, p, v) in enumerate(s.ev["pno"]):      # 曲1の弾き方を写した右手の「ソ」が、ギターのファ♯と半音でぶつかる所は、ファ♯にする
    if p % 12 == 7 and p >= 60 and d >= .45 and k.at(q + .01) in ("Gmaj7", "Bm9", "D/F#", "F#m7", "Bm7"): s.ev["pno"][j] = (q, d, p - 1, v)
    if p % 12 == 6 and p >= 60 and d >= .45 and k.at(q + .01) == "Em9": s.ev["pno"][j] = (q, d, p - 2, v)
# ============ 調声 ============
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); K = KIND.get(n, "verse"); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]; mk = ""
    if K == "chorus" or K == "pre":
        if L >= .95 or x["head"] and K == "chorus": mk += "!"
        if up and x["midi"] >= x["prev"] + 5 and L >= .9: mk += "/"
        return mk + ("~" if L >= 1.4 else "")
    if K in ("bridge", "outro"): return ("?" if L <= .5 and not x["head"] else "") + ("/" if up and x["midi"] >= x["prev"] + 4 and L >= .9 else "") + ("~" if L >= 1.4 else "")
    return ("!" if x["head"] else "?" if L <= .5 and q % 1 > .01 else "") + ("/" if up and x["midi"] >= x["prev"] + 5 and L >= .9 else "") + ("~" if L >= 1.4 else "")
VX = k.vox(); VX.N["voc"] = NOTES; PCS = lambda b, d=0: [x for x in pcs(k.at(b)) if not (k.at(b).endswith(("9", "maj7")) and x == split_(k.at(b))[0] and d >= 1)] or pcs(k.at(b)); UPT = ((3, 0), (4, 0), (5, .8), (7, 2), (8, 1.2), (9, 1.2))
CHO3 = ("あと五本", "あと三本", "もうない"); CN = [e for e in NOTES if k.where(e[0] + 1.1)[0] in CHO3]; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN
VX.N["voc2"] = sorted(sum((VX.under(NOTES, PCS, AT[n] * 4 - 1.1, FIN(n)) for n in CHO3), [])); VX.N["voc3"] = sorted(VX.under(NOTES, PCS, (AT["あと五本"] + 12) * 4 - 1.1, FIN("あと五本"), up=True, table=UPT) + VX.under(NOTES, PCS, (AT["あと三本"] + 8) * 4 - 1.1, FIN("あと三本"), up=True, table=UPT) + VX.under(NOTES, PCS, (AT["もうない"] + 16) * 4 - 1.1, (AT["もうない"] + 24) * 4 - 1.1, up=True, table=UPT) + VX.under(NOTES, PCS, (AT["もうない"] + 27) * 4 + 2, FIN("もうない"), up=True, table=UPT))
def held(N):
    """ハモリの長い音は、和音が変わる所で、その音が次の和音にない時だけ、先に終わる"""
    o = []
    for b, d, p, w in N:
        e = b + d
        for c in range(int(b // 4) + 1, int((e - .05) // 4) + 1):
            if p % 12 not in pcs(k.at(c * 4)): e = c * 4; break
        o.append((b, e - b, p, w))
    return o
VX.N["voc2"], VX.N["voc3"] = held(VX.N["voc2"]), held(VX.N["voc3"])
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({"六本の糸": (-.16, .02), "ぷつん": (-.06, .12), "あと五本": (.16, .26), "背中と右手": (-.1, .04), "幕のうしろ": (-.02, .16), "あと三本": (.2, .28), "ひざと口": (-.24, -.08), "最後の糸": (-.32, .16), "落ちた": (-.32, -.06), "もうない": (.24, .34), "おじぎ": (-.2, -.24)})
    if W("voc"): VX.sing("voc", NOTES, "clear", tune, {"verse": 9, "pre": 11, "chorus": 16, "bridge": 13, "outro": 13}, DY, more=dict(human=.18))
    if W("dbl1"): VX.sing("dbl1", CN, "clear", tune, {"chorus": 10}, [], human=.42, more=SV_(.2, .985))
    if W("dbl2"): VX.sing("dbl2", CN, "clear", tune, {"chorus": 10}, [], human=.42, more=SV_(.2, 1.02))
    if W("voc2"): VX.sing("voc2", VX.N["voc2"], "clear", lambda x: "", {"chorus": 9}, [], human=.3, more=SV_(.45, .97))
    if W("voc3"): VX.sing("voc3", VX.N["voc3"], "clear", lambda x: "", {"chorus": 9}, [], human=.35, more=SV_(.5, 1.05))
k.melodize(NOTES)
# ============ 混ぜる ============
LOUD = {"幕": -12.8, "六本の糸": -15.0, "ぷつん": -14.6, "あと五本": -11.8, "うなずかない": -12.2, "背中と右手": -14.2, "幕のうしろ": -14.2, "あと三本": -11.5, "ひとり舞台": -11.8, "ひざと口": -16.6, "最後の糸": -16.2, "落ちた": -17.4, "もうない": -11.1, "おじぎ": -16.8}
KTGT = [-6, 0, -1.5, -2.5, -2.5, -3.6, -5.6, -9, -14.5]; TOP = 0.0; MONO = 130; KICKS = ("kt",); BASSES = ("bs",); LEADS = {"*": ["ld"], "幕": ["cl"]}; SKIP = ("mel", "hb", "wire", "imp", "bell"); FADE = 2.5; RAMP = .02; LUFS = -12.6; DESC = "仮（重音テトのロック。左のギターが糸を引く手、右のギターが人形）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    return {"kt": d(lv=-16, tr=(3, -1), peak=16, rm=-19, pl=-26), "k2": d(lv=-23, rm=-30, pl=-34), "bs": d(lv=-14.9, eq=[H(38), ("pk", 230, -1.5, 1), ("pk", 850, 2, .8)], comp=(3, 2.3, 16, 140), peak=14, duck=1, rm=-28), "sub": d(lv=-25, eq=[H(26), ("lpf", 900)], duck=2), "hb": d(lv=-24, eq=[H(28)], w=.6, pl=-24, hl=-20), "imp": d(lv=-15, w=1.1, hl=-16),
        "gl": d(lv=-19.4, eq=[H(120), ("pk", 260, -2, 1)], w=.45, pan=-.78, rm=-24, pl=-25, au={"幕": .5, "うなずかない": 1, "ひとり舞台": 0}, **vk(2500, 5)), "gr": d(lv=-20.3, eq=[H(95), ("pk", 300, -2, 1), ("pk", 800, 1.5, .8), ("pk", 3200, -1.5, 1), ("hs", 9000, -1.5)], w=.45, pan=.78, rm=-25, pl=-27, au={"幕": .5, "うなずかない": 1, "ひとり舞台": 0}, **vk(2500, 5)),
        "ga": d(lv=-21.5, eq=[H(140), ("hs", 7500, -1)], w=.6, pan=-.6, rm=-22, pl=-19, hl=-23, au={"幕": 4, "おじぎ": 2}, **vk(2500, 2)), "gb": d(lv=-20.5, eq=[H(140), ("hs", 7500, -1)], w=.6, pan=.6, rm=-22, pl=-18, hl=-22, au={"幕": 3, "おじぎ": 1}, **vk(2500, 2)), "cl": d(lv=-20, eq=[H(160), ("pk", 1200, 1.5, 1)], w=.5, pan=-.62, rm=-23, pl=-19, hl=-23), "ld": d(lv=-18.5, eq=[H(180), ("pk", 3000, -1.5, 1), ("hs", 7000, -2)], pan=.42, w=.7, rm=-24, pl=-18, hl=-21, pt=None), "ac": d(lv=-25, eq=[H(180), ("pk", 230, -2.5, 1), ("hs", 7500, -1)], w=1.2, rm=-25, pl=-26, au={"ぷつん": 3, "幕のうしろ": 2, "六本の糸": 2, "背中と右手": 1.5}, **vk(2700, 3)), "af": d(lv=-21.5, eq=[H(100), ("pk", 220, -2, 1)], w=1.0, pan=.15, rm=-22, pl=-19, hl=-22, **vk(2500, 2)),
        "pno": d(lv=-21, eq=[H(50), ("pk", 300, -2, 1), ("pk", 3200, 1, 1)], comp=(4, 2, 14, 140), w=.95, duck=.6, rm=-23, pl=-24, hl=-27, au={"ひざと口": -1, "最後の糸": 1, "落ちた": 1, "おじぎ": -1, "ひとり舞台": 1, "うなずかない": 1}, **vk(2100, 3)), "og": d(lv=-27, eq=[H(170), ("pk", 340, -2, 1)], w=1.2, rm=-26, hl=-24, duck=1, au={"うなずかない": 2, "ひとり舞台": 2, "幕": 1.5}, **vk(1800, 3)), "ss": d(lv=-27, eq=[H(230), ("pk", 400, -2, 1), ("hs", 8000, -3)], w=1.2, duck=2, pl=-22, hl=-25, au={"うなずかない": 2, "ひとり舞台": 2}, **vk(2300, 4)), "cho": d(lv=-27, eq=[H(220)], w=1.2, hl=-18, **vk(2000, 2)),
        "oj": d(lv=-25, eq=[H(260), ("pk", 3300, -1.5, 1), ("hs", 8500, -2)], w=1.0, pan=-.25, duck=1.5, pl=-19, hl=-24, au={"ひとり舞台": 1.5}, **vk(2600, 3)), "bell": d(lv=-28, eq=[H(400)], pl=-15, hl=-16), "wire": d(lv=-19, eq=[H(300)], pan=.2, pl=-14, hl=-14), "_verbduck": dict(pl=1.5, hl=1.5, rm=.5)} | ({} if vocal else {"mel": d(lv=-18)})
VOX = dict(vx=VX, main="voc", duo=[("dbl1", -10.5, -.85, .2), ("dbl2", -10.5, .85, .2)], hold=2.0, bright=0, air=-17, back=[("voc2", 7.5, .75), ("voc3", 9, .85)], lift=[((AT["もうない"] + 28) * 4 - 1.6, (AT["もうない"] + 31) * 4 + 2, 1.6), ((AT["あと三本"] + 9) * 4, (AT["あと三本"] + 12) * 4, 1.0)], target={"*": 1.1, "六本の糸": 1.6, "ぷつん": 1.8, "背中と右手": 1.6, "幕のうしろ": 1.8, "ひざと口": 1.6, "最後の糸": 1.4, "落ちた": 1.6, "おじぎ": 1.6}, plate={"*": -19, "ひざと口": -16, "最後の糸": -16, "落ちた": -14, "おじぎ": -16}, hall={"*": -26, "ひざと口": -20, "最後の糸": -20, "落ちた": -17, "おじぎ": -19})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
songrun.main(globals())
