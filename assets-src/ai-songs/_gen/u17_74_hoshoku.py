#!/usr/bin/env python3
# U17-74「補色残像」（ほしょくざんぞう・仮）— 重音テト（ウィスパー）の Kawaii future bass。152（スネアは半分の速さ）。ハ長調 ⇔ ハ短調。
# 2026-12-28 17:29 「日付変更線」のはじめの2分に「良い」。同じ作り方で、つぎの曲。19:46 はじめの1分46秒に「良い」→ 1曲にした
# 物語: 赤いものを長く見つめたあと、白い壁を見ると、同じ形の、反対の色（緑）が見える。まばたきをすると、消えていく。駅のホームで、赤いコートのきみを見つめすぎた。電車が連れていったあと、白い壁に、緑のきみが立っている。
#   まばたきをしない。泣いているんじゃない、目がかわくだけ。強く見ていたぶんだけ、消えるのがおそい。……自分で、目をとじる。目をあけると、壁は白い。反対の色どうしを、ぜんぶ足すと、白になる。
# この曲だけのもの:
#   ① 音の「反対の色」: ハ長調の音を、まん中（ミ♭とミのあいだ）で上下さかさまにすると、ちょうどハ短調になる（高さ p → 151−p）。前奏の形・サビの旋律を、さかさまにしたものが「反対の色」
#   ② はじめの、ちょうど30秒は、耳で残像を作る時間。「目を とじて 三十秒 この 音だけ きいて いて」。同じ明るい形だけをくり返して、30秒で、ぷつんと消える。そのあと、反対の色の形が鳴る
#   ③ 刻みにも「反対の色」がある: 元の色の和音が鳴る所（PM）と、反対の色の和音が鳴る所（NM）は、ぴったり入れちがい。2つを重ねると、16個のすき間が、ぜんぶうまる（最後の「白」で重ねる）
#   ④ サビは、前半8小節が元の色（当たって消える和音）、後半8小節が反対の色（同じ旋律のさかさま。和音は、ふくらんで、ぷつっと止まる＝時間の向きもさかさま）
#   ⑦ 「ひとつ まばたき……よっつ まばたき」: まばたきのたびに、場面が飛ぶ（階段 → 夜 → 雪 → 何もない）。伴奏も、そのたびに、まるごと入れかわる
#   ⑧ 白: ミとラを、となりのファとソに寄せると、明るい・暗いを決める音が消えて、旋律が「白」になる。白い旋律を、上下さかさまの2つの声で同時に歌うと、いつも3度か5度で、きれいに合う。そのあと、白い旋律はそのまま、下の和音だけが、元の色と反対の色を行き来する＝ぜんぶの色
#   ⑨ おわりは、はじめの形。「もう 目を あけて いいよ」。まばたきのあと、はじめと同じ「ほら」
#   ⑤ まばたき: 余韻もふくめて、ぜんぶの音が一瞬だけ消える（songrun の BLINK）。「まばたきを しない」の8小節は、逆に、一度も音がとぎれない
#   ⑥ 「白い 壁」の4小節だけ、和音に3度（明るい・暗いを決める音）がない＝色がない。「みどりが ひとつ」で、3度がもどってくる
# 使わないもの: ジャズ・はねるリズム・クラップ・上がっていく効果音・やまびこ・まるいプラック（ポコポコ）・開いたハイハットの裏打ち・歌をなぞるリード・オーケストラの楽器
# 使い方: python3 u17_74_hoshoku.py sing [voc・dbl1・dbl2・voc2・vch] | render [パート…] | mix 出力.flac | scenes 曲.flac | loo 場面 | clash | json 出力.json
from pk_lib import *
TITLE = "補色残像（仮）"; BPM = 152
SC = [("三十秒", 19), ("裏返る", 8), ("赤いコート", 16), ("まばたきをしない", 8), ("みどりの色", 8), ("もういない", 8), ("まぶたの裏", 12), ("ひとつ", 4), ("ふたつ", 4), ("みっつ", 4), ("よっつ", 4), ("赤いもの", 8), ("目をそらす", 8), ("重なる", 4), ("白", 8), ("ぜんぶの色", 8), ("白の音", 8), ("目をあけて", 12)]
KIND = {"三十秒": "intro", "裏返る": "solo", "赤いコート": "verse", "まばたきをしない": "pre", "みどりの色": "chorus", "もういない": "chorus", "まぶたの裏": "bridge", "ひとつ": "verse", "ふたつ": "verse", "みっつ": "verse", "よっつ": "verse", "赤いもの": "chorus", "目をそらす": "chorus", "重なる": "intro", "白": "chorus", "ぜんぶの色": "chorus", "白の音": "solo", "目をあけて": "outro"}
k = Kit(BPM, SC, KIND, "/tmp/song74", seed=174, sw16=.02, tail=4.0); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z; nm = songvoc.nm
for n, p in dict(kt=19, k2=21, hk=20, sub=36, bs=40, rb=38, rf=81, r2=81, gw=101, ky=93, wk=100, pno=62, ss=79, nc=79, pop=115, pad=84, cho=86, bell=83, dp=85, sn=78, mel=88).items(): s.use(n, p, **(dict(opt=dict(pump=0, close=1)) if n == "ss" else dict(opt=dict(pump=0)) if n == "nc" else dict(opt=dict(echo=0)) if n in ("rf", "r2") else {}))
POS = "Fmaj9|Em7 Am7"
k.chords({"三十秒": "|".join([POS] * 9) + "|Am7", "裏返る": "Eb69|Fm7 Cm7|Eb69|Fm7 Cm7|Abmaj7|Bb6|Cm9|Cm9", "赤いコート": "Cm9|Cm9|Abmaj7|Abmaj7|Eb/G|Eb/G|Bb6|Bb6|Csus2|Csus2|Fsus2|Gsus4|Eb69|Fm9|Gm7|Gm7", "まばたきをしない": "Fm9|Fm9|Eb/G|Eb/G|Abmaj7|Abmaj7|G7sus4|G7sus4",
          "みどりの色": "Fmaj9|Em7 Am7|Dm7|G6|Fmaj9|G6|Em7 Am7|Cmaj9", "もういない": "Eb69|Ab6 Cm7|Bb9sus4|Fm7|Eb69|Ab6|Fm7 Cm7|Fm9",
          "まぶたの裏": "Abmaj7|Abmaj7|Eb/G|Eb/G|Fm9|Fm9|Cm9|Cm9|Abmaj7|Bb6|Cm9|Cm9", "ひとつ": "Cm9|Fm9|Gm7|Abmaj7", "ふたつ": "Abmaj7|Abmaj7|Eb/G|Eb/G", "みっつ": "Fm9|Fm9|Cm9|Cm9", "よっつ": "Abmaj7|Abmaj7|G7sus4|G7sus4",
          "赤いもの": "Fmaj9|Em7 Am7|Dm7|G6|Fmaj9|G6|Em7 Am7|Cmaj9", "目をそらす": "Eb69|Ab6 Cm7|Bb9sus4|Fm7|Eb69|Ab6|Fm7 Cm7|Bb9sus4", "重なる": "Fsus2|Gsus4|Csus2|G7sus4", "白": "Fsus2|Gsus4|Csus2|G7sus4/D|Fsus2|G7sus4|G7sus4|Csus2",
          "ぜんぶの色": "Abmaj7|Bb6|F6|Dm7|Fm9|Bb6|G7sus4|G7sus4 Cadd9", "白の音": "Abmaj7|Bb6|F6|Dm7|Fm9|Bb6|G7sus4|G7sus4 Cadd9", "目をあけて": POS + "|" + POS + "|" + POS + "|" + POS + "|Fmaj9|Cmaj9|Cadd9|Cadd9"})
flip = lambda p: 151 - p      # 音の「反対の色」。72（ド）⇔ 79（ソ）・74（レ）⇔ 77（ファ）・76（ミ）⇔ 75（ミ♭）・81（ラ）⇔ 70（シ♭）
# ============ 歌 ============
R8 = lambda n: " | ".join(["r4"] * n)
SING = {
    "三十秒": R8(2) + " | r.5 G4め1 C5お.5 C5と.5 D5じ.5 C5て1 | r1 C5さ.5 C5ん.5 D5じゅ.5 D5う.5 C5び.25 C5よ.75 | r1 G4こ.5 C5の.5 D5お.5 C5と.5 C5だ.5 D5け.5 | r1 E5き1 D5い.5 C5て.5 C5い.5 C5て.5 | " + R8(6)
        + " | r1 E5な.5 E5に.5 D5も1 C5し.5 D5な.5 | E5く.5 D5て.5 r.5 C5い.5 D5い.5 E5か.5 D5ら1 | r1 E5き.5 E5え.5 G5る1 E5と.5 D5こ.5 | D5ろ.5 C5お.5 r.5 D5み.5 D5て.5 E5い.5 C5て1 | " + R8(2) + " | r2 C5ほ.5 E5ら1 r.5",
    "裏返る": R8(8),
    "赤いコート": "r1 G4あ.5 C5か.5 C5い1 r.5 Bb4こ.5 | C5お.5 Eb5と.5 D5の1 r.5 C5き.5 Bb4み.5 C5お.5 | D5み.5 D5て1 C5い.5 C5た2 | r4 | r1 G4で.5 G4ん.5 Bb4しゃ1 Bb4が.5 r.5 | r.5 D5き.5 Eb5て1 r.5 C5つ.5 C5れ.5 D5て.5 | D5いっ1 Bb4た3 | r4 | "
        "r1 C5し.5 C5ろ.5 F5い1 D5か.5 C5べ.5 | G4に1 r.5 G4き.5 C5み.5 D5の.5 C5か.5 D5た.5 | F5ち1 D5の1.5 r1.5 | r4 | r1 Eb5み.5 Eb5ど.5 D5り1 C5が.5 r.5 | r.5 C5ひ.5 D5と.5 Eb5つ1 r.5 D5たっ1 | F5て.5 D5い1 D5る2.5 | r4",
    "まばたきをしない": "C5ま.5 C5ば.5 C5た.5 D5き.5 Eb5お1 D5し.5 C5な.5 | D5い4 | D5き.5 D5え.5 D5て.5 Eb5し.5 F5ま1 Eb5う.5 D5か.5 | Eb5ら4 | Eb5な.5 Eb5い.5 Eb5て.5 F5い.5 G5る1 F5ん.5 Eb5じゃ.5 | F5な1.5 G5い2.5 | G5め1 F5が.5 F5か1 D5わ.5 C5く1 | D5だ1 D5け1.75 r1.25",
    "みどりの色": "r.5 E5き.5 G5み.5 E5の.5 A5み.5 A5ど.5 G5り.5 E5の.5 | D5い1.5 D5ろ.5 C5が2 | r.5 D5こ.5 D5こ.5 E5に.5 C5の.5 D5こっ1 G5て.5 | E5い1.5 D5る2 r.5 | r.5 E5つ.5 D5よ.5 E5く.5 G5み.5 A5て.5 G5い.5 E5た.5 | G5ぶ1 E5ん.5 D5だ1 E5け1.5 | r.5 G5き1 E5え.5 D5る.5 C5の.5 E5が1 | D5お.5 D5そ.5 C5い2 r1",
    "もういない": "r.5 Eb5ほ.5 C5ん.5 Eb5と.5 Bb4わ.5 Bb4も.5 C5お.5 Eb5い.5 | F5な1.5 F5い.5 G5の2 | r.5 F5わ.5 F5かっ.5 Eb5て.5 G5い.5 F5る1 C5の.5 | Eb5に1.5 F5ね2 r.5 | r.5 Eb5ま.5 F5ば.5 Eb5た.5 C5き.5 Bb4し.5 C5な.5 Eb5い.5 | C5あ1 Eb5い.5 F5だ1 Eb5わ1.5 | r.5 C5ま1 Eb5だ.5 F5き.5 G5え.5 Eb5な1 | F5い.5 F5で.5 G5ね2 r1",
    "まぶたの裏": "r1 G4ま.5 Bb4ぶ1 C5た1 C5お.5 | r.5 Eb5と.5 D5じ.5 C5て1 C5も1 r.5 | r1 Bb4ま.5 C5だ.5 r.5 Eb5そ.5 D5こ.5 C5に.5 | Bb4い1 G4る2 r1 | r1.5 C5く.5 C5ら.5 D5い1 r.5 | Eb5と.5 D5こ.5 C5ろ.5 C5だ1 Bb4と1 r.5 | r1 G4き.5 C5み.5 C5わ1 r.5 D5よ.5 | Eb5く.5 r.5 D5ひ.5 C5か.5 D5る2 | " + R8(4),
    "ひとつ": "r1 Eb5ひ.5 D5と.5 C5つ1 r1 | r.5 G4ま.5 C5ば.5 C5た.5 D5き1 r1 | r.5 C5か.5 D5い.5 Eb5だ.5 F5ん.5 G5お1 r.5 | F5の.5 Eb5ぼ.5 F5る2 r1", "ふたつ": "r1 F5ふ.5 Eb5た.5 D5つ1 r1 | r.5 Bb4ま.5 D5ば.5 D5た.5 Eb5き1 r1 | r1 F5よ1 Eb5る.5 D5に.5 r.5 C5なっ.5 | D5て.5 Eb5い.5 D5る2 r1",
    "みっつ": "r1 G5みっ1 F5つ1 r1 | r.5 C5ま.5 Eb5ば.5 Eb5た.5 F5き1 r1 | r1 G5ゆ.5 F5き.5 Eb5が1 r.5 D5つ.5 | Eb5もっ.5 D5て.5 C5い.5 D5る1.5 r1", "よっつ": "r1 C5よっ1 Bb4つ1 r1 | r.5 G4ま.5 Bb4ば.5 Bb4た.5 C5き1 r1 | r1 C5き.5 D5み.5 Eb5の.5 D5い.5 C5ろ.5 C5が.5 | D5み.5 D5え.5 C5な.5 D5い1.5 r1",
    "赤いもの": "r.5 E5あ.5 G5か.5 E5い.5 A5も.5 A5の.5 G5だ.5 E5け.5 | D5み1.5 D5て.5 C5る2 | r.5 D5き.5 D5み.5 E5に.5 C5あ.5 D5い1 G5た.5 | E5く1.5 D5て2 r.5 | r.5 E5き.5 D5み.5 E5の.5 G5く.5 A5ち.5 G5べ.5 E5に.5 | G5ぽ1 E5す.5 D5と1 E5も1.5 | r.5 G5じっ1 E5と.5 D5み.5 C5つ.5 E5め1 | D5て.5 D5る.5 C5よ2 r1",
    "目をそらす": "r.5 Eb5め.5 C5お.5 Eb5そ.5 Bb4ら.5 Bb4し.5 C5た.5 Eb5ら.5 | F5き1.5 F5み.5 G5が2 | r.5 F5し.5 F5ろ.5 Eb5い.5 G5か.5 F5べ1 C5に.5 | Eb5い1.5 F5る2 r.5 | r.5 Eb5ま.5 F5ば.5 Eb5た.5 C5き.5 Bb4お.5 C5し.5 Eb5た.5 | C5ぶ1 Eb5ん.5 F5だ1 Eb5け1.5 | r.5 C5う1 Eb5す.5 F5く.5 G5な.5 Eb5る1 | F5の.5 F5に.5 G5ね2 r1",
    "重なる": R8(4),
    "白": "r.5 F5あ.5 G5か.5 F5と.5 G5み.5 G5ど.5 G5り.5 F5お.5 | D5た1.5 D5す.5 C5と2 | r.5 D5し.5 D5ろ.5 F5に.5 C5な.5 D5る1 G5ん.5 | F5だっ1.5 D5て2 r.5 | r.5 F5な.5 D5ん.5 F5に.5 G5も.5 G5な.5 G5い.5 F5と.5 | G5お1 F5もっ.5 D5て1 F5た1.5 | r.5 G5こ1 F5の.5 D5か.5 C5べ.5 F5に1 | D5き.5 D5み.5 C5が2 r1",
    "ぜんぶの色": "r.5 F5す.5 G5べ.5 F5て.5 G5の.5 G5い.5 G5ろ.5 F5で.5 | D5い1.5 D5る.5 C5の2 | r.5 D5み.5 D5え.5 F5て.5 C5い.5 D5な1 G5い.5 | F5だ1.5 D5け2 r.5 | r.5 F5ま.5 D5ば.5 F5た.5 G5き.5 G5し.5 G5て.5 F5も.5 | G5い1 F5い.5 D5よ1 F5ね1.5 | r.5 G5き1 F5え.5 D5な.5 C5い.5 F5ん1 | D5だ.5 D5か.5 C5ら2 r1",
    "白の音": R8(8), "目をあけて": R8(2) + " | r1 G4も.5 C5お.5 C5め1 D5お.5 r.5 | E5あ.5 D5け.5 C5て1.5 r1.5 | r1 C5い.5 E5い1 D5よ1.5 | ~1 r3 | " + R8(5) + " | r2 C5ほ.5 E5ら1 r.5"}
NOTES = k.sung(SING); PN, NN_ = [[e for e in NOTES if AT[n] * 4 - .01 <= e[0] < FIN(n) - .01] for n in ("みどりの色", "もういない")]
NEU = lambda p: {76: 77, 81: 79, 75: 74, 70: 72}.get(p, p)      # 白: 明るい・暗いを決める音（ミ・ラ・ミ♭・シ♭）を、となりの、色のない音（ド・レ・ファ・ソ）へ寄せる
WN = [e for e in NOTES if AT["白"] * 4 - .01 <= e[0] < FIN("ぜんぶの色") - .01]; WM = [(b, d, flip(p), w) for b, d, p, w in WN]      # 白い旋律と、その上下さかさま（もう1つの声が、同じ言葉を歌う）
assert {(a[2] - b[2]) % 12 for a, b in zip(WN, WM)} <= {3, 7, 9, 5}, "白い旋律のさかさまが、3度・5度で合っていない"
assert [(flip(e[2]), round(e[0] % 32 - AT["みどりの色"] * 4 % 32, 3) % 32) for e in PN] == [(e[2], round(e[0] % 32 - AT["もういない"] * 4 % 32, 3) % 32) for e in NN_], "サビの後半が、前半のさかさまになっていない"
k.lead(NOTES)
# ============ 道具 ============
RG = np.random.default_rng(174)
RP = ("E5 . G5 . . E5 . C5 . . D5 . E5 . . .", "G5 . A5 . . G5 . E5 . . D5 . C5 . . .")      # 前奏の形（元の色）
RN = tuple(" ".join(x if x == "." else nm(flip(n2m(x))) for x in t.split()) for t in RP)      # 反対の色: 上がる所は下がり、下がる所は上がる
PM, NM = "O__O__O_..O_O_..", "........O_....O_"      # 元の色の刻みと、反対の色の刻み（元の色が鳴っていない所だけ）
assert all((a in "O_") != (b in "O_") for a, b in zip(PM, NM)), "2つの刻みを重ねても、すき間がうまらない"
def riff(st, b, i, v, tr=0, neg=False, d=.42, only=None, T=None):
    """前奏の形を1小節。i＝0・1（2小節で1まわり）。T＝ほかの形"""
    X = (T or (RN if neg else RP)[i % 2]).split()
    for j, x in enumerate(X):
        if x != "." and (only is None or j in only): L = next((q for q in range(j + 1, 16) if X[q] != "."), 16) - j; s.add(st, b * 4 + j / 4 + RG.normal(0, .003), min(L / 4 * .9, d * (1.6 if L >= 3 else 1)), n2m(x) + tr, v + (6 if j in (0, 10) else 0) + (4 if j == 5 else 0) + RG.normal(0, 3))
def ch(st, b, pat, v, lo=57, hi=76, n=4, gate=.88, reg=None, **o): k.comp(st, b, pat, v=v, reg=reg or st, lo=lo, hi=hi, n=n, gate=gate, **o)
def dr(st, b, v=1.0, **K): s.dr(st, b, v=v, **K)
def bass(st, b, pat, v=98, lo=None, gate=.96): k.bl(st, b, pat, v, gate=gate, lo=lo)
VCH = []
def vc(b, T, syl, tr=0):
    """声のかけら（本物の歌の声だけ。声のシンセを重ねると、2つの声がぶつかって、にごった）"""
    X = T.split(); I = [j for j, x in enumerate(X) if x != "."]; y = syl.split()
    for n_, j in enumerate(I): L = ((I[n_ + 1] if n_ + 1 < len(I) else 16) - j) / 4; VCH.append((b * 4 + j / 4, min(.9, L), n2m(X[j]) + tr, y[n_ % len(y)]))
SW = []      # 反対の色の和音: ふくらんで、ぷつっと止まる所 (はじめの拍, 終わりの拍)
def swell(b, pat, v=92, lo=53, hi=70, **o):      # 和音のいちばん上は、旋律より下に置く（上の場所を旋律にあけると、どの場面も聞きやすくなった）
    if "O" not in pat: return
    ch("nc", b, "O_______________" if len(k.cs(b)) == 1 else "O_______O_______", v, lo, hi, gate=1.0, **o); i = 0
    while i < 16:
        if pat[i] == "O":
            j = i + 1
            while j < 16 and pat[j] == "_": j += 1
            SW.append((b * 4 + i / 4, b * 4 + j / 4)); i = j
        else: i += 1
# ============ 1. 三十秒（同じ明るい形だけ。2小節に1つずつ、役が足されて、色が濃くなる。30秒で、ぷつん） ============
b0 = AT["三十秒"]
for i in range(18):
    b = b0 + i; w = min(1, i / 16); riff("rf", b, i, 80 + 14 * w); s.add("gw", b * 4, 3.4, n2m("E5" if i % 2 == 0 else "G5") - 12, 46 + 14 * w)
    if i >= 4: s.add("sub", b * 4, 3.7 if i % 2 == 0 else 1.9, k.rt(k.ch(b), 26), 70 + 14 * w); i % 2 and s.add("sub", b * 4 + 2, 1.8, k.rt(k.ch(b, 1), 26), 70 + 14 * w)
    if i >= 6: ch("ky", b, ("..O___..O_____..", "O___..O_..O___..")[i % 2] if i < 14 else PM, 74 + 14 * w, 53, 72, gate=.8)
    if i >= 8: dr("k2", b, K="o...o...o...o...", H="..x...x...x...x." if i < 12 else "..x.x.x...x.x.x.", v=.66 + .26 * w)
    if i >= 10: riff("r2", b, i, 62 + 12 * w, 12, only=(2, 7, 12)); ch("ss", b, ("O_______________", "O_______O_______")[i % 2], 50 + 34 * w, 53, 72, gate=.98, avoid=(72,) if i in (13, 15) else ())
    if i >= 12: dr("kt", b, S="........o.......", v=.8 + .14 * w); bass("bs", b, ("r-----r-..r-r---", "r-----..r---r-..")[i % 2] if i < 14 else "r--r--r-..r-r-..", 84 + 14 * w)
    if i >= 14: ch("pop", b, PM, 80 + 10 * w, 55, 74, gate=.7); dr("k2", b, SS="...x......x....." if i % 2 else "......x...x.....", v=.8)
    if i >= 16: riff("bell", b, i, 70, 12, only=(0, 5, 10)); dr("kt", b, K="O.....O...O.....", H="x.x.x.xxx.x.x.x." if i == 16 else "x.x.x.x.xxx.xxxx", v=.9)
# ============ 2. 裏返る（反対の色。声のかけらが、さかさまの形を歌う。和音は、低い音が当たったあとに、ふくらむ） ============
b0 = AT["裏返る"]
CP = ("..O_____..O_____", "..O_____..O_____", "..O_____..O_____", "..O_____..O___O_", "..O___..O___..O_", "..O___..O___..O_", "O_______________", "................")
BP = ("r-----r-..r-r---", "r-----r-..r---i-", "r-----r-..r-r---", "r-----r-..r-R-i-", "r-----r-..r-r-R-", "r-----r-r---r-i-", "r---------------", "r-----..........")
KN = ("O.....O...O.....", "O.....O...O.....", "O.....O...O.....", "O..O..O...O...O.", "O.....O...O.....", "O.....O.....O...", "O...............", "................")
SN = ("........O.......", "........O......-", "........O.......", "........O...o.oo", "........O.......", "........O.-.o.o.", "........o.......", "................")
HN = ("x...x...x...x.x.", "x...x...x.x.x...", "x...x.x.x...x.x.", "x...x...x.x.xxxx", "x.x.x.x.x.x.x.x.", "x.x.x.x.x.xxx.xx", "x...x...x...x...", "x...x...........")
for i in range(8):
    b = b0 + i; v = (94, 94, 96, 96, 98, 100, 84, 70)[i]; swell(b, CP[i], v, 53, 71, avoid=(75,) if i > 5 else ())
    bass("rb", b, BP[i], 100 if i < 6 else 84); bass("sub", b, BP[i], 92, 26); dr("kt", b, K=KN[i], S=SN[i], v=1.0); dr("kt", b, H=HN[i], v=.84 if i < 6 else .6)
TV = (RN[0], RN[1], RN[0], RN[1], "Eb5 . G5 . . C6 . Bb5 . . G5 . Eb5 . . .", "F5 . G5 . . Bb5 . G5 . . F5 . D5 . . .", "Eb5 . . D5 . . C5 . . . . . G4 . . .")
for i, T in enumerate(TV): vc(b0 + i, T, ("お い あ お い あ", "え お い あ お い")[i % 2])
for i, p in ((0, "Eb6"), (2, "Eb6"), (4, "C6")): s.add("bell", (b0 + i) * 4, 3.0, n2m(p), 78)
riff("rf", b0 + 6, 0, 70, neg=True, only=(10, 12)); riff("rf", b0 + 7, 1, 64, neg=True); s.hit("kt", b0 * 4, "C1", 104); s.hit("kt", (b0 + 4) * 4, "C2", 96)
# ============ 3. 赤いコート（4小節ごとに、伴奏の役が入れかわる: 赤いコート → 電車 → 白い壁 → みどり） ============
b0 = AT["赤いコート"]
for i in range(4):      # 赤いコート: あたたかい鍵盤と、低い音。歌の「コートの」「見て いた」のあとに、和音がこたえる
    b = b0 + i; ch("wk", b, ("O_____..O_O_....", "..O___..O_____..", "O_____..O_O_....", "O___O_..O_O___..")[i], 84, 53, 71, gate=.92); s.add("sub", b * 4, 2.6 if i % 2 == 0 else 1.6, k.rt(k.ch(b), 26), 86); i % 2 and s.add("sub", b * 4 + 2.5, 1.2, k.rt(k.ch(b), 26) + 7, 78)
    dr("k2", b, K=("o.........o.....", "o......o........")[i % 2], SS="................" if i < 2 else "........x.......", v=.84)
riff("rf", b0 + 3, 1, 70, neg=True, only=(5, 7, 10, 12))
for i in range(4):      # 電車: 「タタン・タタン」の刻み。走りだして、遠ざかる
    b = b0 + 4 + i; w = (1, 1, .84, .6)[i]; dr("k2", b, SS="o.x.....o.x.....", H="......x.......x." if i < 3 else "................", K="o.......o......." if i < 3 else "o...............", v=.86 * w)
    bass("bs", b, "r-r-r-r-r-r-r-r-" if i < 3 else "r-r-r-r-r-......", 82 * w, gate=.7); s.add("sub", b * 4, 3.6 if i < 3 else 2.4, k.rt(k.ch(b), 26), 78 * w); ch("wk", b, "O_______O_______" if i < 3 else "O_____________..", 74, 55, 72, gate=.98)
s.mel("ky", b0 + 6, "r:2 F5,Bb5:.5 r:.25 F5,Bb5:.25 D5,G5:1", v=74); s.mel("ky", b0 + 7, "r:.5 D5,G5:.5 r:.25 C5,F5:.25 Bb4,D5:1.5 r:1", v=66)
for i, t in enumerate(("G5:1 D5:1 C5:.5 G4:1.5", "r:.5 C5:.5 D5:1 G5:2", "F5:1 G5:.5 C5:2.5", "D5:1 C5:.5 G4:.5 D5:1 G5:1")): s.mel("gw", b0 + 8 + i, t, v=78 + i * 3); s.mel("pad", b0 + 8 + i, ("C4,D4,G4:4", "C4,D4,G4:4", "C4,F4,G4:4", "C4,D4,G4:4")[i], v=58, gate=1.0)      # 白い壁: 3度のない音だけ。太鼓も低い音もない
for i in range(4):      # みどり: 3度がもどって、さかさまの形が、はじめて、ぜんぶ鳴る
    b = b0 + 12 + i; riff("rf", b, i, 78 + i * 3, neg=True, T=None if i < 2 else ("D5 . Bb4 . . D5 . G5 . . F5 . D5 . . .", "D5 . G4 . . Bb4 . D5 . . F5 . G5 . . .")[i - 2]); ch("wk", b, ("O_______O_____..", "O_____..O_______", "O_______O___O___", "O___O___O_O_O_O_")[i], 80 + i * 3, 53, 71, gate=.94); s.add("sub", b * 4, 3.7, k.rt(k.ch(b), 26), 84); s.mel("pad", b, ("Bb3,Eb4,G4:4", "Ab3,C4,Eb4:4", "Bb3,D4,F4:4", "Bb3,D4,F4:4")[i], v=56 + i * 4, gate=1.0)
    dr("k2", b, K=("o.........o.....", "o......o..o.....", "o.........o.....", "o...o...o.o.o.o.")[i], SS=("........x.......", "........x..x....", "........x.......", "........x...x.x.")[i], H=("..x...x...x...x.", "..x...x...x...x.", "x.x.x.x.x.x.x.x.", "x.x.x.x.x.xxxxxx")[i], v=.84 + i * .03)
# ============ 4. まばたきをしない（1度も、とぎれない。のばす音の上に、同じ音の刻みが、少しずつ細かくなる） ============
b0 = AT["まばたきをしない"]
HV = ("Ab3,C4,Eb4,G4", "Ab3,C4,Eb4,G4", "Bb3,Eb4,G4", "Bb3,Eb4,G4", "Ab3,C4,Eb4,G4", "Ab3,C4,Eb4,G4", "C4,D4,F4,G4", "C4,D4,F4,G4")
def nogap(b, i, n, v, last=False, V=None):
    """とぎれない音: のばす和音2つ・うねる低音・同じソの刻み"""
    L = 3 if last else 4
    for st, a in (("pad", 62), ("cho", 48)): s.mel(st, b, f"{V}:{L}" + (" r:1" if last else ""), v=a + v, gate=1.02 if not last else .99)
    s.add("sub", b * 4, L if not last else 2.95, k.rt(k.ch(b), 26), 78 + v / 2); s.add("rb", b * 4, L if not last else 2.95, k.rt(k.ch(b), 38 if i < 4 else 26), 60 + v)
    for j in range(n * L // 4): s.add("ky", b * 4 + j * 4 / n, 4 / n * .7, n2m("G4"), 62 + v + (8 if j % (n // 4) == 0 else 0) + RG.normal(0, 2)); i >= 4 and j % 2 == 0 and s.add("pno", b * 4 + j * 4 / n, 4 / n * .9, n2m("G5"), 48 + v)
for i in range(8):
    nogap(b0 + i, i, 4 if i < 2 else 8 if i < 6 else 16, i * 4, i == 7, HV[i])
    dr("k2", b0 + i, K="o...o...o...o..." if i < 7 else "o...o...o.......", H="................" if i < 2 else "x.x.x.x.x.x.x.x." if i < 6 else "xxxxxxxxxxxxxxxx" if i < 7 else "xxxxxxxxxxxx....", v=.62 + i * .04)
# ============ 5. みどりの色（目に残った色が見えている。元の色の側。和音と低い音とキックが、いっしょに当たる。すき間で、前奏の形が光る） ============
b0 = AT["みどりの色"]
CB = (PM, "O__O__O_..O_____", PM, "O_____O_..O_O_O_", PM, "O__O__O_O__O__O_", "O_______O_______", "O_______O___....")
BB = ("r--r--r-..r-r-..", "r--r--r-..r-----", "r--r--r-..r-R-..", "r-----r-..r-R-i-", "r--r--r-..r-r-..", "r--r--r-r--r--i-", "r-------r-------", "r-------r---....")
KB = ("O.....O...O.....", "O..O......O.....", "O.....O...O.....", "O.....O...O...O.", "O.....O...O.....", "O..O..O.....O...", "O...............", "O.......O.......")
SB = ("........O.......", "........O......-", "........O.......", "........O...o...", "........O.......", "........O....o.o", "........O.......", "............o...")
HB = ("x.x.x.xxx.x.x.x.", "x.x.xxx.x.x.x.x.", "x.x.x.xxx.x.x.x.", "x.x.x.x.x.x.xxxx", "x.xxx.xxx.xxx.xx", "x.xxx.xxx.xxxxxx", "x...x...x...x...", "x...x...x.......")
for i in range(8):
    b = b0 + i; v = 98 if i not in (6,) else 92; ch("ss", b, CB[i], v, 57, 76, gate=.88); ch("pop", b, CB[i], v - 6, 60, 79, gate=.6); bass("bs", b, BB[i], 100); bass("sub", b, BB[i], 92, 26)
    dr("kt", b, K=KB[i], S=SB[i], v=1.0); dr("hk", b, S=SB[i].replace("-", ".").replace("o", "."), v=.7); dr("kt", b, H=HB[i], v=.84); i < 6 and dr("k2", b, SS=("...x......x.....", "......x....x....")[i % 2], v=.7)
    if i in (1, 5): riff("rf", b, 1, 86, only=(7, 10, 12) if i == 1 else (7, 10))
    if i == 3: riff("rf", b, 0, 92); riff("r2", b, 0, 80, 12, only=(5, 10, 12))
    if i in (0, 2, 4): s.mel("pno", b, {0: "r:2 C5,E5,G5:.5 r:.5 E5,G5,C6:1", 2: "r:2 A4,D5,F5:.5 r:.5 D5,F5,A5:1", 4: "r:2 C5,E5,G5:.5 r:.5 E5,G5,C6:1"}[i], v=76)
for i, p in ((0, "E6"), (4, "G6")): s.add("bell", (b0 + i) * 4, 3.0, n2m(p), 80)
s.hit("kt", b0 * 4, "C1", 112); s.hit("kt", (b0 + 4) * 4, "C2", 92)
# ============ 6. もういない（同じ旋律のさかさま。和音は、すき間でふくらんで、ぷつっと止まる。言葉に合わせて、2小節ごとに形が変わる） ============
b0 = AT["もういない"]
swell(b0, "....O___......O_", 96); swell(b0 + 1, "....O___........", 96); swell(b0 + 2, NM, 96); swell(b0 + 3, "....O___O_______", 92)
bass("rb", b0, "........r-r-r-..", 98); bass("sub", b0, "........r-r-r-..", 92, 26); bass("rb", b0 + 1, "r--r--r-........", 98); bass("sub", b0 + 1, "r--r--r---------", 90, 26); bass("rb", b0 + 2, "r--r--r-..r-R-..", 98); bass("sub", b0 + 2, "r--r--r-..r-R-..", 92, 26); bass("rb", b0 + 3, "r--r--r-r-------", 94); bass("sub", b0 + 3, "r--r--r-r-------", 90, 26)
for i, (K_, S_, H_2) in enumerate((("..........O.....", "........O.......", "........x.x.x.x."), ("O.....O.........", "................", "x.x.x.x........."), ("O.....O...O.....", "........O.......", "x.x.x.xxx.x.x.x."), ("O..O..O.........", "........O.......", "x.x.xxx.x...x..."))): dr("kt", b0 + i, K=K_, S=S_, v=1.0); dr("hk", b0 + i, S=S_, v=.7); dr("kt", b0 + i, H=H_2, v=.8)
vc(b0 + 3, ". . . . . . . . G5 . Eb5 . C5 . Bb4 .", "あ お い あ"); s.add("bell", b0 * 4 + 2, 3.0, n2m("Eb6"), 78)      # はじめの2拍は、声だけ（「ほんとは」）。3拍めで、全員が入る
for i in range(4, 6): nogap(b0 + i, 5, 16, 24, False, ("Bb3,Eb4,G4", "Ab3,C4,Eb4,F4")[i - 4]); dr("k2", b0 + i, K="o...o...o...o...", H="x.x.x.x.x.x.x.x.", v=.8); dr("kt", b0 + i, S="........O.......", v=.86)
for i in range(6, 8): b = b0 + i; riff("rf", b, i, 82 - (i - 6) * 8, neg=True, only=None if i == 6 else (0, 2, 5, 7)); s.mel("pad", b, ("Ab3,C4,Eb4:2 C4,Eb4,G4:2", "Ab3,C4,F4:2.5 r:1.5")[i - 6], v=60 - (i - 6) * 8, gate=1.0); s.add("sub", b * 4, 1.9 if i == 6 else 1.6, k.rt(k.ch(b), 26), 80); i == 6 and s.add("sub", b * 4 + 2, 1.9, k.rt(k.ch(b, 1), 26), 76)
dr("k2", b0 + 6, K="o...............", H="x...x...x...x...", v=.66)
b1 = AT["みどりの色"]
for st in list(s.P):
    if st not in ("mel",): k.cut(st, (b1 + 7) * 4 + 3.48, (b1 + 8) * 4 - .02)
BLINK = [((AT["三十秒"] + 18) * 4 - .02, 1.75), ((AT["まばたきをしない"] + 7) * 4 + 3.0, .97), ((b1 + 7) * 4 + 3.5, .47), ((b0 + 7) * 4 + 3.02, .95)]
# ============ 7. まぶたの裏（目をとじた。音が、ぜんぶ、まぶたの内がわで鳴る。心臓だけが動く） ============
def cut_all(a, z, keep=("mel",)): [k.cut(st, a, z) for st in s.P if st not in keep]
def blinkat(beat, L): cut_all(beat - .02, beat + L - .03); BLINK.append((beat, L))
b0 = AT["まぶたの裏"]
for i in range(12):
    b = b0 + i; c = k.ch(b); s.add("dp", b * 4, 4.02, k.rt(c, 36), 78); s.add("dp", b * 4, 4.02, k.rt(c, 36) + next(x for x in (7, 8, 3, 4, 5) if (k.rt(c, 36) + x) % 12 in pcs(c)), 62); s.add("sub", b * 4, 3.8, k.rt(c, 26), 78); ch("pad", b, "O_______________", 52, 53, 68, gate=1.02)
    s.hit("k2", b * 4, "K", 76); s.hit("k2", b * 4 + .5, "K", 58)
    if i in (2, 4, 6): riff("gw", b, i, 74, -12, neg=True, d=1.2, only=(0, 5, 10))
for i, T in enumerate((RN[0], RN[1], RN[0])): vc(b0 + 8 + i, " ".join(x if j in ((0, 5, 10), (0, 5, 10), (0, 2, 5, 7, 10, 12))[i] else "." for j, x in enumerate(T.split())), "あ お い")
for i in range(3): riff("gw", b0 + 8 + i, i, 78 + i * 4, 0, neg=True, d=1.0, T="D5 . Bb4 . . D5 . F5 . . G5 . F5 . . ." if i == 1 else None)
s.mel("gw", b0 + 11, "Eb5:1 D5:1 C5:2", v=80); blinkat((b0 + 11) * 4 + 3.0, .95)
# ============ 8. 四つのまばたき（1つごとに、時間が飛ぶ。伴奏が、まるごと入れかわる） ============
b0 = AT["ひとつ"]      # 階段: 1段ずつ、のぼる
for i, (T, B_) in enumerate((("C4 D4 Eb4 F4 G4 Bb4 C5 D5", "C2:1 D2:1 Eb2:1 F2:1"), ("F4 G4 Ab4 Bb4 C5 D5 Eb5 G5", "F2:1 G2:1 Ab2:1 Bb2:1"), ("G4 Bb4 C5 D5 F5 G5 Bb5 C6", "G2:1 A2:1 Bb2:1 B2:1"), ("C5 Eb5 G5 Ab5 G5 C6 Eb6", "C3:1 Ab2:2 r:1"))):
    b = b0 + i; [s.add("rf", b * 4 + j / 2 + RG.normal(0, .004), .42, n2m(x), 78 + j * 2 + i * 3) for j, x in enumerate(T.split()[:8 if i < 3 else 6])]; s.mel("bs", b, B_, v=92, gate=.8); dr("k2", b, K="o...o...o...o..." if i < 3 else "o...o...o.......", SS="....x.......x..." if i < 3 else "....x...........", H="..x...x...x...x." if i < 3 else "..x...x.........", v=.9); ch("wk", b, "..O_....O___....", 74, 53, 69, gate=.8)
blinkat((b0 + 3) * 4 + 3.0, .95)
b0 = AT["ふたつ"]      # 夜: 深い低音と、遠いあかり
for i in range(4):
    b = b0 + i; s.add("rb", b * 4, 3.9 if i < 3 else 2.9, k.rt(k.ch(b), 26), 74); s.add("sub", b * 4, 3.9 if i < 3 else 2.9, k.rt(k.ch(b), 26), 84); ch("dp", b, "O_______________" if i < 3 else "O___________....", 74, 48, 65, gate=1.0); dr("kt", b, K="O.........O.....", S="........O......." if i < 3 else "........O.o.....", H="x...x...x...x..." if i < 3 else "x...x...x.......", v=.78)
[ch("wk", b0 + i, ("..O____.....O___", "..O____.O_______", "..O____.....O___", "..O____.....")[i], 78, 59, 68, gate=1.0) for i in range(4)]; [s.add("gw", (b0 + i) * 4 + q, 1.6, n2m(p), 46) for i, q, p in ((0, 3.5, "G5"), (1, 3.0, "Eb5"), (2, 3.5, "Bb5"))]; blinkat((b0 + 3) * 4 + 3.0, .95)
b0 = AT["みっつ"]      # 雪: 低い音も、太鼓もない。高い所から、ひとつずつ
for i, T in enumerate(("G6:.5 r:.5 Eb6:.5 r:1 C6:.5 r:1", "r:.5 D6:.5 r:1 G5:.5 r:.5 Eb6:1", "D6:.5 r:1 Bb5:.5 r:.5 G5:.5 r:1", "Eb6:.5 r:.5 D6:.5 r:.5 C6:1 r:1")): s.mel("sn", b0 + i, T, v=70, gate=1.3); s.mel("gw", b0 + i, T, v=44, gate=1.0); ch("pad", b0 + i, "O_______________" if i < 3 else "O___________....", 68, 56, 70, gate=1.0); ch("sn", b0 + i, "O_______________" if i < 3 else "O___________....", 56, 48, 63, gate=1.0)
blinkat((b0 + 3) * 4 + 3.0, .95)
b0 = AT["よっつ"]      # 何もない: 声と、同じソの音だけ
for j in range(4): s.add("ky", b0 * 4 + j * 2, 1.2, n2m("G4"), 66 + j)
for j in range(8): s.add("ky", (b0 + 2) * 4 + j / 2, .36, n2m("G4"), 70 + j * 2)
for j in range(14): s.add("ky", (b0 + 3) * 4 + j / 4, .18, n2m("G4"), 84 + j); j % 2 == 0 and s.add("pno", (b0 + 3) * 4 + j / 4, .4, n2m("G5"), 70 + j)
for i in (2, 3): s.add("sub", (b0 + i) * 4, 3.9 if i == 2 else 3.4, 31, 78 + i * 4); ch("pad", b0 + i, "O_______________" if i == 2 else "O_____________..", 56 + i * 6, 53, 69, gate=1.0); dr("k2", b0 + i, K="o...o...o...o..." if i == 2 else "o...o...o.o.o.o.", H="................" if i == 2 else "xxxxxxxxxxxxxx..", v=.8 + i * .04)
blinkat((b0 + 3) * 4 + 3.5, .47)
# ============ 9. 赤いもの（赤いものをさがして、走る。1拍ずつ踏む太鼓。和音は、2小節めから、拍のうらでひらく。1小節めは、声と太鼓と低い音だけ） ============
b0 = AT["赤いもの"]
CR = ("..O_..O_..O_..O_", "..O_..O_..O_..O_", "..O_..O_..O_..O_", "..O_..O_..O_OOO_", "..O_..O_..O_..O_", "..O_..O_..O_O_O_", "..O_..O_..O_..O_", "O_______O___....")
BR = ("r-..r-..r-..r-R-", "r-..r-..r-..r-..", "r-..r-..r-..r-R-", "r-..r-..r-r-R-i-", "r-..r-..r-..r-R-", "r-..r-..r-..r-i-", "r-..r-..r-..r-..", "r-------r---....")
for i in range(8):
    b = b0 + i; i and ch("ss", b, CR[i], 98, 57, 74, gate=.94); i and ch("pop", b, CR[i], 90, 60, 77, gate=.7); bass("bs", b, BR[i], 102, gate=.9); bass("sub", b, BR[i], 90, 26); dr("kt", b, K="O...O...O...O..." if i < 7 else "O.......O.......", S=("....O.......O...", "....O.......O..-", "....O.......O...", "....O...O.o.OOoO")[i % 4] if i < 7 else "........O.......", H="..x...x...x...x." if i < 7 else "................", v=1.0); dr("k2", b, H="x.xxx.xxx.xxx.xx" if i < 7 else "x...x...x.......", v=.8)
    if 0 < i < 7 and i % 2 == 0: riff("rf", b, i, 88, only=(0, 2, 10, 12) if i % 4 == 0 else (10, 12))
    elif i < 7: riff("rf", b, i, 88, only=(7, 10) if i == 5 else (7, 10, 12))
for i, p in ((0, "E6"), (4, "G6")): s.add("bell", (b0 + i) * 4, 3.0, n2m(p), 80); s.hit("kt", (b0 + i) * 4, "C1" if i == 0 else "C2", 108)
blinkat((b0 + 7) * 4 + 3.5, .47)
# ============ 10. 目をそらす（見ていないほうの壁に、きみがいる。「まばたきを した ぶんだけ」で、伴奏も、まばたきのように消える） ============
b0 = AT["目をそらす"]
swell(b0, "O_______O_______", 94); swell(b0 + 1, "O_______O_______", 94); swell(b0 + 2, "O___O___O___O___", 94); swell(b0 + 3, "O_______O_______", 92)
for i, (B_, K_, S_, H_2) in enumerate((("r-------r-----r-", "O.......O.....O.", "................", "x...x...x...x..."), ("r-------r-------", "O.......O.......", "................", "x...x...x...x..."), ("r--r--r-..r-R-..", "O.....O...O.....", "........O.......", "x.x.x.xxx.x.x.x."), ("r--r--r-r-------", "O..O..O.........", "........O.......", "x.x.xxx.x...x..."))): bass("rb", b0 + i, B_, 98); bass("sub", b0 + i, B_, 90, 26); dr("kt", b0 + i, K=K_, S=S_, H=H_2, v=.94)
riff("rf", b0 + 1, 1, 84, neg=True, only=(7, 10, 12)); vc(b0 + 3, ". . . . . . . . G5 . Eb5 . C5 . Bb4 .", "あ お い あ"); s.add("bell", b0 * 4, 3.0, n2m("Eb6"), 78)
for i in (4, 5):      # 4分の1拍ずつ、鳴って、消える
    ch("ss", b0 + i, "O_..O_..O_..O_..", 82, 53, 70, gate=.8); ch("pop", b0 + i, "O_..O_..O_..O_..", 74, 55, 70, gate=.7); bass("rb", b0 + i, "r-..r-..r-..r-..", 96, gate=.8); bass("sub", b0 + i, "r-..r-..r-..r-..", 88, 26, gate=.8); dr("kt", b0 + i, K="O...O...O...O...", S="........O.......", v=.94)
for i in (6, 7): riff("rf", b0 + i, i, 84 - (i - 6) * 8, neg=True, only=None if i == 6 else (0, 2, 5, 7)); ch("pad", b0 + i, "O_______O_______" if i == 6 else "O_________......", 60 - (i - 6) * 6, 53, 69, gate=1.0); s.add("sub", (b0 + i) * 4, 1.9, k.rt(k.ch(b0 + i), 26), 80); i == 6 and s.add("sub", (b0 + 6) * 4 + 2, 1.9, k.rt(k.ch(b0 + 6, 1), 26), 76)
dr("k2", b0 + 6, K="o...............", H="x...x...x...x...", v=.66); blinkat((b0 + 7) * 4 + 3.02, .95)
# ============ 11. 重なる（元の色の形と、反対の色の形を、白い音にして、重ねていく） ============
nt = lambda T, f: " ".join(x if x == "." else nm(f(n2m(x))) for x in T.split()); WP_ = tuple(nt(T, NEU) for T in RP); WNR = tuple(nt(T, flip) for T in WP_)      # 白い形と、そのさかさま
b0 = AT["重なる"]
for i in range(4):
    b = b0 + i; i in (0, 2, 3) and riff("rf", b, i, 82 + i * 3, T=WP_[i % 2]); i in (1, 2, 3) and riff("gw", b, i, 88 + i * 2, T=WNR[(i + 1) % 2 if i == 1 else i % 2], d=.6); s.add("sub", b * 4, 3.8, k.rt(k.ch(b), 26), 74 + i * 4); ch("pad", b, "O_______________", 56 + i * 6, 53, 69, gate=1.0)
    if i >= 2: dr("k2", b, K="o...o...o...o...", H="x.x.x.x.x.x.x.x." if i == 2 else "xxxxxxxxxxxxxxxx", v=.8 + i * .05)
dr("kt", b0 + 3, S="........o.o.oooo", v=.9)
# ============ 12. 白（和音に3度がない。元の色の刻みと、反対の色の刻みが、同時に鳴って、すき間がぜんぶうまる。声は、上下さかさまの2つ） ============
b0 = AT["白"]
def full(b0, n, lv, sw=True, col=False, solo=False):
    for i in range(n):
        b = b0 + i; e = i % 4
        if solo and i == 0: ch("ss", b, "O___............", 96 + lv, 55, 72); ch("pop", b, "O_..............", 90 + lv, 57, 74); s.add("sub", b * 4, .9, k.rt(k.ch(b), 26), 90); dr("kt", b, K="O...............", v=1.0); swell(b, "........O_______", 90); dr("kt", b, S="..............oo", v=.8); continue
        ch("ss", b, PM if i != n - 1 else "O_______O___....", 92 + lv, 55, 72, gate=.86); ch("pop", b, PM if i != n - 1 else "O_______O___....", 86 + lv, 57, 74, gate=.6); sw and i != n - 1 and swell(b, NM, 94 + lv)
        bass("rb" if not col else "bs", b, ("r--r--r-..r-r-..", "r--r--r-..r-----", "r--r--r-..r-R-..", "r--r--r-r-r-R-i-")[e] if i != n - 1 else "r-------r---....", 98 + lv); bass("sub", b, "r--r--r-..r-r-.." if i != n - 1 else "r-------r---....", 92, 26)
        dr("kt", b, K=("O.....O...O.....", "O.....O...O.....", "O..O..O...O.....", "O.....O.O...O...")[e] if i != n - 1 else "O.......O.......", S=("........O.......", "........O......-", "........O.......", "........O...o.oo")[e] if i != n - 1 else "............o...", v=.92 if not col else 1.0); dr("kt", b, H=("x.x.x.xxx.x.x.x.", "x.x.xxx.x.x.x.x.", "x.x.x.xxx.x.x.x.", "x.x.x.x.x.xxxxxx")[e] if i != n - 1 else "x...x...x.......", v=.84); col and i != n - 1 and dr("k2", b, SS=("...x......x.....", "......x....x....")[i % 2], v=.7)
full(b0, 8, -4, solo=True); [riff("rf", b0 + i, i, 84, T=WP_[i % 2], only=(7, 10, 12)) for i in (1, 3, 5)]; s.add("bell", b0 * 4, 3.0, n2m("G6"), 80); s.add("bell", (b0 + 4) * 4, 3.0, n2m("C6"), 78); s.hit("kt", b0 * 4, "C1", 106)
cut_all((b0 + 7) * 4 + 3.0, (b0 + 8) * 4 - .03)
# ============ 13. ぜんぶの色（白い旋律はそのまま。下の和音が、反対の色と元の色を、行き来する） ============
b0 = AT["ぜんぶの色"]; full(b0, 8, 4, col=True); [riff("rf", b0 + i, i, 90, T=WP_[i % 2], only=(7, 10, 12)) for i in (1, 3, 5)]
for i in range(7): s.mel("pno", b0 + i, "r:2 C5,D5,G5:.5 r:.5 D5,G5,C6:1" if i % 2 == 0 else "r:2 D5,F5,G5:.5 r:.5 D5,F5,D6:1", v=78)
for i, p in ((0, "G6"), (4, "C6")): s.add("bell", (b0 + i) * 4, 3.0, n2m(p), 82); s.hit("kt", (b0 + i) * 4, "C1" if i == 0 else "C2", 114)
cut_all((b0 + 7) * 4 + 3.0, (b0 + 8) * 4 - .03)
# ============ 14. 白の音（声のかけらが、白い形と、そのさかさまを、同時に歌う） ============
b0 = AT["白の音"]; full(b0, 8, 4, sw=False, col=True)
for i in range(7): vc(b0 + i, WP_[i % 2], ("お い あ お い あ", "え お い あ お い")[i % 2]); riff("rf", b0 + i, i, 92, T=WNR[i % 2]); i >= 4 and riff("r2", b0 + i, i, 80, 12, T=WP_[i % 2], only=(0, 5, 10))
for i, p in ((0, "G6"), (4, "G6")): s.add("bell", (b0 + i) * 4, 3.0, n2m(p), 82); s.hit("kt", (b0 + i) * 4, "C1" if i == 0 else "C2", 114)
cut_all((b0 + 7) * 4 + 3.0, (b0 + 8) * 4 - .03)
# ============ 15. 目をあけて（はじめの形。2小節に1つずつ、役がへっていく。さいごに、まばたき → 「ほら」） ============
b0 = AT["目をあけて"]
for i in range(10):
    b = b0 + i; riff("rf", b, i, 90 - i, d=.5); s.add("gw", b * 4, 3.4, n2m("E5" if i % 2 == 0 else "G5") - 12, 60 - i)
    if i < 6: s.add("sub", b * 4, 3.7 if len(k.cs(b)) == 1 else 1.9, k.rt(k.ch(b), 26), 82 - i * 2); len(k.cs(b)) == 2 and s.add("sub", b * 4 + 2, 1.8, k.rt(k.ch(b, 1), 26), 80 - i * 2)
    if i < 4: dr("k2", b, K="o...o...o...o..." if i < 2 else "o.......o.......", H="..x...x...x...x." if i < 2 else "................", v=.8)
    if i < 8: ch("ky", b, ("..O___..O_____..", "O___..O_..O___..")[i % 2], 76 - i, 53, 70, gate=.8)
riff("rf", b0 + 10, 0, 78, T="E5 . G5 . . E5 . C5 . . . . . . . .", d=.9); s.add("gw", (b0 + 10) * 4, 3.4, n2m("E4"), 50); blinkat((b0 + 11) * 4 - .02, 1.75)
NPT = [(0, -60)] + [q for a, e in SW for q in ((a - .012, -60), (a, -22 if e - a < .8 else -30), (e - .06, 0), (e - .02, -60))]
# ============ 調声 ============
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]; mk = ""
    if KIND[n] == "chorus":
        if L >= .95 or x["head"]: mk += "!"
        if up and x["midi"] >= x["prev"] + 4 and L >= .9: mk += "/"
        return mk + ("~" if L >= 1.4 else "")
    if n == "まばたきをしない": return ("!" if x["head"] else "") + ("~" if L >= 1.7 else "")
    return ("?" if L <= .5 and not x["head"] else "") + ("/" if up and x["midi"] >= x["prev"] + 4 and L >= .9 else "") + ("~" if L >= 1.9 else "")
VX = k.vox(); VX.N["voc"] = NOTES; PCS = lambda b, d=0: [x for x in pcs(k.at(b)) if not (k.at(b).split("/")[0].endswith(("maj7", "maj9")) and x == split_(k.at(b))[0] and d >= .45)] or pcs(k.at(b))
CN = PN + NN_ + [e for e in NOTES if AT["赤いもの"] * 4 - .01 <= e[0] < FIN("目をそらす") - .01 or AT["ぜんぶの色"] * 4 - .01 <= e[0] < FIN("ぜんぶの色") - .01]; VX.N["vn"] = WM; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN; VX.N["voc2"] = sorted(VX.under(NOTES, PCS, (AT["みどりの色"] + 4) * 4 - .1, (AT["みどりの色"] + 6) * 4) + VX.under(NOTES, PCS, (AT["もういない"] + 4) * 4 - .1, (AT["もういない"] + 6) * 4) + VX.under(NOTES, PCS, (AT["赤いもの"] + 4) * 4 - .1, (AT["赤いもの"] + 6) * 4) + VX.under(NOTES, PCS, (AT["目をそらす"] + 4) * 4 - .1, (AT["目をそらす"] + 6) * 4))
VO = "whisper"
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({"三十秒": (-.3, -.2), "赤いコート": (-.24, -.02), "まばたきをしない": (-.1, .26), "みどりの色": (.26, .32), "もういない": (.2, .02), "まぶたの裏": (-.36, -.3), "ひとつ": (-.24, -.2), "ふたつ": (-.22, -.18), "みっつ": (-.3, -.26), "よっつ": (-.34, -.1), "赤いもの": (.26, .32), "目をそらす": (.2, .02), "白": (.12, .22), "ぜんぶの色": (.3, .36), "目をあけて": (-.3, -.34)}); CL = dict(sCons=1.4, zCons=2.2, consMain=1, burst=1.1)
    if W("voc"): VX.sing("voc", NOTES, VO, tune, {"intro": 8, "verse": 8, "pre": 10, "chorus": 13, "bridge": 7, "outro": 8}, DY, more=dict(human=.18, hCons=2.0) | CL)
    if W("dbl1"): VX.sing("dbl1", CN, VO, tune, {"chorus": 9}, [], human=.4, more=SV_(.2, .985) | CL)
    if W("dbl2"): VX.sing("dbl2", CN, VO, tune, {"chorus": 9}, [], human=.4, more=SV_(.2, 1.02) | CL)
    if W("voc2"): VX.sing("voc2", VX.N["voc2"], VO, lambda x: "", {"chorus": 8}, [], human=.3, more=SV_(.45, .97) | CL)
    if W("vn"): VX.sing("vn", WM, VO, tune, {"chorus": 11}, [], human=.3, more=SV_(.5, .985) | CL)
    if W("vch"): VX.chops("vch", VCH, gate=.42, voice=VO, tune=lambda x: "", vib={"solo": 0, "chorus": 0, "bridge": 0}, dyn=[], human=.1)
s.use("vch", 87); s.ev["vch"] = []
k.melodize(NOTES)
# ============ 混ぜる ============
LOUD = {"三十秒": -15, "裏返る": -11.4, "赤いコート": -15.6, "まばたきをしない": -14, "みどりの色": -11, "もういない": -12.6, "まぶたの裏": -16.6, "ひとつ": -15, "ふたつ": -14, "みっつ": -16.4, "よっつ": -16, "赤いもの": -10.9, "目をそらす": -12.4, "重なる": -14.4, "白": -11.8, "ぜんぶの色": -10.8, "白の音": -10.8, "目をあけて": -15.6}
KTGT = [-4, 0, -2, -3, -3.4, -4.4, -6.2, -8.6, -13]; TOP = 0.0; MONO = 130; KICKS = ("kt", "k2"); BASSES = ("bs", "rb"); LEADS = {"三十秒": ["rf"], "*": ["rf"]}; SKIP = ("mel", "vch"); FADE = 1.6; RAMP = .02; LUFS = -13.5; DESC = "仮（重音テトの Kawaii future bass。はじめの30秒で耳に残像を作って、みどりの色へ裏返る）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    C = {"kt": d(lv=-17.5, tr=(3, -1), peak=16, rm=-27, pl=-30, eqs={"裏返る": [("pk", 7000, 2, .7)]}), "k2": d(lv=-21, tr=(2, 0), rm=-26, pl=-26), "hk": d(lv=-23, tr=(3, -1), rm=-30, pl=-34), "sub": d(lv=-20.5, eq=[H(25), ("lpf", 900)], duck=2, au={"裏返る": -2}), "bs": d(lv=-20.5, eq=[H(50), ("pk", 260, -1.5, 1)], w=.6, lo=150, duck=2.5), "rb": d(lv=-20.5, eq=[H(45), ("pk", 260, -1.5, 1)], w=.8, lo=150, duck=2.5, au={"裏返る": -2, "ふたつ": -3}),
        "rf": d(lv=-18.5, eq=[H(260), ("pk", 3400, -1.5, 1), ("hs", 9000, -2)], w=1.0, pan=-.12, duck=.8, pl=-17, hl=-18, pt=[(0, 3.2), (AT["三十秒"] * 4 + 16, 2.2), (AT["三十秒"] * 4 + 40, 0)], au={"みどりの色": -1, "赤いコート": -1}, **vk(2500, 3)), "r2": d(lv=-25, eq=[H(500), ("hs", 9000, -2)], w=1.1, pan=.35, pl=-15, hl=-16), "gw": d(lv=-27, eq=[H(240)], w=1.2, pl=-18, hl=-17, eqs={"まぶたの裏": [("lpf", 1500)]}, au={"赤いコート": 6, "まぶたの裏": 7, "みっつ": 3, "重なる": 6}), "ky": d(lv=-20, eq=[H(140), ("pk", 330, -2, 1), ("hs", 8000, -1)], w=1.0, pan=.12, duck=1.5, rm=-24, pl=-19, hl=-22, **vk(2300, 3)),
        "wk": d(lv=-20, eq=[H(110), ("pk", 320, -2, 1), ("hs", 5000, 2)], w=1.05, duck=1.5, rm=-23, pl=-19, hl=-22, **vk(2100, 3)), "pno": d(lv=-23, eq=[H(60), ("pk", 300, -2, 1)], w=1.0, duck=1, rm=-23, pl=-19, hl=-21, **vk(2100, 3)),
        "ss": d(lv=-20, eq=[H(190), ("pk", 400, -2, 1), ("hs", 7500, -3)], w=1.12, duck=2.5, rm=-28, pl=-22, hl=-27, **vk(2300, 4)), "pop": d(lv=-22.5, eq=[H(210), ("hs", 7500, -2)], w=1.1, duck=2, pl=-20, hl=-25, **vk(2500, 3)), "nc": d(lv=-14.5, eq=[H(190), ("pk", 400, -2, 1), ("hs", 6500, -3)], w=1.12, duck=1.5, pl=-19, hl=-21, pt=NPT, eqs={"裏返る": [("hs", 4000, 4)]}, au={"裏返る": 6, "もういない": 1, "目をそらす": 4}, **vk(2300, 4)),
        "pad": d(lv=-22, eq=[H(180), ("pk", 350, -2, 1)], eqs={"まぶたの裏": [("lpf", 1200)]}, w=1.2, pl=-20, hl=-22, **vk(2000, 3)), "cho": d(lv=-25, eq=[H(220), ("pk", 400, -2, 1)], w=1.2, pl=-19, hl=-21, **vk(2000, 3)), "sn": d(lv=-21, eq=[H(120), ("pk", 300, -2, 1)], w=1.15, pl=-14, hl=-15, **vk(2200, 2)), "dp": d(lv=-22, eq=[H(60), ("pk", 250, -2, 1)], w=1.1, pl=-19, hl=-19, **vk(1500, 2)), "bell": d(lv=-25.5, eq=[H(400), ("hs", 9000, -2)], w=1.1, pl=-15, hl=-16), "vch": d(lv=-17.5, eq=[H(260), ("pk", 420, -2, 1), ("pk", 2800, 2, .9), ("hs", 7000, 2)], comp=(-2, 3, 4, 60), w=1.0, duck=1, pl=-17, hl=-21), "_verbduck": dict(pl=2, hl=2, rm=.5)}
    if not vocal: C["mel"] = d(lv=-18)
    return C
VOX = dict(vx=VX, main="voc", duo=[("dbl1", -10, -.85, .2), ("dbl2", -10, .85, .2), ("vn", -3, .3, .15)], hold=2.0, bright=0, air=-15.5, back=[("voc2", 7.5, .75)], target={"*": 1.8, "三十秒": 3.2, "赤いコート": 2.6, "まばたきをしない": 2.0, "みどりの色": 2.4, "もういない": 3.0, "まぶたの裏": 3.6, "ひとつ": 2.6, "ふたつ": 2.8, "みっつ": 3.4, "よっつ": 3.4, "赤いもの": 3.1, "目をそらす": 3.3, "白": 2.2, "ぜんぶの色": 2.0, "目をあけて": 3.2}, plate={"*": -18, "三十秒": -18, "赤いコート": -17, "まぶたの裏": -22, "みっつ": -14, "目をあけて": -18}, hall={"*": -24, "三十秒": -22, "赤いコート": -22, "もういない": -20, "まぶたの裏": -28, "みっつ": -18, "目をあけて": -22})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
songrun.main(globals())
