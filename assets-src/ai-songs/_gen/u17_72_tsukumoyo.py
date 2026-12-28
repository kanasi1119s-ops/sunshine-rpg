#!/usr/bin/env python3
# 【止めた曲・未完成・送っていない】2026-12-28 15:09「強いて言うなら、編曲のレベルが低い」を受けて止めた。台本の途中。まだ動かない（こと の飾り音で止まる）。使うときは、流れと編曲から作り直す
# U17-72「九十九夜」（つくもよ・仮）— 重音テト（クリア）の、箏とギターの和風ロック。104・イ短調。125小節・約4分50秒。
# 2026-12-28 人間「とりあえず、明日の深夜2時まてひたすら曲作って。」（題材・ジャンル・歌詞は、こちらで決めた）。旭さんは「ロック × 和楽器」も好きなので
# 物語: 昔から伝わる「百夜通い（ももよがよい）」を元にした（作者のいない古い伝説。百の夜、通ってくれたら、と言われた人が、毎晩通い、九十九夜めに雪の中でたおれる）。歌は、戸の内がわで待つ人の目で、新しく書いた。
#   たわむれに言った言葉を、あなたはまるごと信じた。毎晩、戸をたたく音がひとつ。木の実がひとつ、ふえる。はじめは数えていただけの「わたし」が、いつのまにか、待っている。
#   百夜め。音がしない。雪の中を走る。手のひらに、さいごの木の実。今夜からは、わたしが通います。
# この曲だけのもの:
#   ① 1小節が、1つの夜。曲のはじめから九十九小節めまで、どの小節の頭でも、戸をたたく音が1回だけ鳴る。百小節めは、鳴らない
#   ② 歌詞の夜の数と、小節の番号が合っている（十七夜は17小節め、二十日は20、四十夜は40、五十夜は50、六十夜は60、七十夜は70、九十夜は90小節め）。93小節めからは、のこりの夜を数える（ななつ・むっつ・いつつ……）
#   ③ 百回めの音は、曲のいちばん最後に鳴る。たたくのは、わたし
#   ④ 主役は箏。Aメロと前奏は、箏の昔からの音のならび（ミ・ファ・ラ・シ・ド）だけで弾く
# 使わないもの: オーケストラの楽器・クラップ・上がっていく効果音・やまびこ・歌をなぞるリード・ギターのビブラート・刻みで始まる前奏・ジャズの弾き方
# 使い方: python3 u17_72_tsukumoyo.py sing [voc・dbl1・dbl2・voc2・voc3] | render [パート…] | mix 出力.flac [bgm] | scenes 曲.flac | loo 場面 | clash | json 出力.json
from pk_lib import *
TITLE = "九十九夜（仮）"; BPM = 104
SC = [("戸をたたく音", 8), ("たわむれ", 8), ("十七夜", 8), ("かぞえて", 16), ("雪の日", 4), ("傘もささずに", 8), ("木の実の糸", 8), ("七十夜", 16), ("八十夜", 8), ("九十夜", 8), ("あといくつ", 7), ("百夜め", 2), ("走って", 16), ("わたしが通います", 8)]
KIND = {"戸をたたく音": "intro", "たわむれ": "verse", "十七夜": "pre", "かぞえて": "chorus", "雪の日": "solo", "傘もささずに": "verse", "木の実の糸": "pre", "七十夜": "chorus", "八十夜": "solo", "九十夜": "bridge", "あといくつ": "build", "百夜め": "bridge", "走って": "chorus", "わたしが通います": "outro"}
k = Kit(BPM, SC, KIND, "/tmp/song72", seed=72, tail=5.0); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z
for n, p in dict(kt=20, k2=1, pc=21, bs=26, b2=29, sub=36, gl=45, gr=135, ac=55, af=56, ld=48, am=53, ko=144, k3=144, pno=62, ps=63, ss=79, cho=86, pad=85, air=84, bell=83, imp=103, mel=88).items(): s.use(n, p, **(dict(opt=dict(pump=0, close=1)) if n == "ss" else {}))
V1 = "Am|Fmaj7|Esus4|Am|F|Am|Bm7b5|E7b9"; CO = "F|C/E|Am7|Em7|Fmaj7|G|C|E7sus4 E7"; C2 = "F|C/E|Dm9|Em7|Fmaj7|G|Am7|Am7"
k.chords({"戸をたたく音": "Am|Fmaj7|Esus4|Am|Am|Fmaj7|Bm7b5|E7b9", "たわむれ": V1, "十七夜": "Dm9|G|Cmaj7|Fmaj7|Dm9|Em7|Fmaj7|E7sus4 E7", "かぞえて": CO + "|" + C2, "雪の日": "Am|Fmaj7|Dm9|E7b9", "傘もささずに": V1, "木の実の糸": "Dm9|G|Cmaj7|Fmaj7|Dm9|Em7|Fmaj7|E7sus4 E7", "七十夜": CO + "|" + C2, "八十夜": "Am|F|C/E|G|Am|F|Dm7|E7b9",
          "九十夜": "Fmaj7|Em7|Dm9|Am|Fmaj7|Em7|Dm9|E7sus4", "あといくつ": "F|G|Am|C|Dm9|Em7|E7sus4 E7", "百夜め": "Am|Esus4", "走って": CO + "|" + C2, "わたしが通います": "Fmaj7|Em7|Dm9|Am|Am|Fmaj7|Esus4|Am"})
# ============ 歌（「~」＝前の音をのばす。「って」の「っ」は、短い休み） ============
UP = "A4か.25 C5ぞ.25"; HK = "E5え.75 A5て1.25 r.5 G5か.25 E5ぞ.25 D5え.75 E5て.25 | ~1 r.5 C5よ.5 D5る.5 E5お.5 G5か.25 E5ぞ.25 D5え.5"
R4 = " | ".join(["r4"] * 4)
SING = {
    "戸をたたく音": R4 + " | " + R4,
    "たわむれ": "r.5 E4ひゃ.5 A4く.5 B4の1 C5よ.5 B4る.5 A4お.5 | r.5 A4か.5 C5よ.5 r.25 B4て.25 B4く.5 C5れ.5 E5た.5 C5ら.5 | r.5 E4こ.5 F4の.5 A4と1 B4お.5 r.5 E4あ.5 | A4け.5 B4て.5 r.25 C5あ.25 B4げ.5 A4ま.5 B4しょ.5 A4お1 | "
               "r.5 C5た.5 C5わ.25 B4む.25 C5れ.5 E5に1 r.5 E5い.25 r.25 | F5た.5 E5こ.5 C5と.5 B4ば1 A4お.5 r1 | r.5 B4あ.25 B4な.25 D5た.5 D5わ.5 F5ま.5 E5る.25 D5ご.25 F5と1 | E5し.5 F5ん.5 E5じ.5 D5た1 r1.5",
    "十七夜": "A4じゅ.5 A4う.5 D5し.25 D5ち.25 E5や1 r.25 C5つ.25 D5き.5 E5が.5 | G5き.5 F5れ.5 E5い.5 D5で1 r1.5 | r4 | C5は.25 C5つ.25 E5か1 r.5 E5あ.5 G5め.5 F5が.5 E5ひ.5 | F5ど.5 E5く.5 D5て1 r.5 A4と.25 D5の.25 E5す.5 F5き.5 | E5ま.5 D5か.5 B4ら1 r.5 E5の.5 D5ぞ.5 B4い.5 | "
             "C5た.5 E5ら1 r.5 C5あ.25 C5な.25 E5た.5 F5の.5 E5そ.5 | D5で.5 B4が.5 r.25 B4ぬ.25 E5れ.5 D5て.5 B4い.5 B4た.5 " + UP,
    "かぞえて": HK + " | C5て1 r.5 A4と.5 C5ぐ.5 D5ち.25 E5に.75 r.5 | E5ひ.25 D5と.25 E5つ1 r.25 B4き.25 D5の.5 D5み.25 E5が.75 G5ふ.5 | E5え.5 D5る1 r.5 C5あ.5 E5け.25 F5て.75 r.5 | D5し.25 E5ま.25 G5え.75 D5ば.75 r.25 D5お.25 E5わ.25 F5る.75 E5こ.5 | G5い.75 E5な.25 D5ら1 r.5 C5も.25 D5お.25 E5す.25 E5こ.25 D5し.5 | E5だ.5 B4け.5 r.25 B4た.25 D5た.25 D5い.25 E5て.5 D5い.5 B4て.5 " + UP + " | "
              + HK + " | C5て1 r.5 A4な.5 C5ま.5 D5え.25 E5も.75 r.5 | E5ま.5 D5だ.5 r.5 B4よ.5 D5べ.5 E5な.5 G5い.5 E5ま.5 | E5ま1 r.5 C5ゆ.5 E5き.25 F5が.75 r.5 E5ふ.25 r.25 | G5て.5 D5も.5 r.25 D5た.25 E5た.25 F5い.25 G5て.75 F5い.5 E5る.75 | ~1 r1 C5あ.25 C5な.25 D5た.5 E5の.5 r.5 | E5し.5 E5じゅ.5 D5う.5 C5や2.5",
    "雪の日": R4,
    "傘もささずに": "r.5 E4か.5 A4さ.5 B4も1 C5さ.5 B4さ.5 A4ず.5 | A4に.5 r.5 C5た.5 r.25 B4て.25 C5い.5 E5る1.5 | r.5 E4こ.5 F4え.5 A4お1 B4か.5 A4け.5 F4て.5 | E4も.5 r.5 C5い.5 B4い.5 A4の.5 B4に1.5 | "
                  "r.5 C5と.5 C5お.25 B4と.25 C5お.5 E5は.5 D5ん.25 C5ぶ.25 B4ん.5 r.5 | E5ご.5 E5じゅ.5 F5う.5 E5や1.5 r1 | r.5 B4わ.25 B4た.25 D5し.5 D5の.5 F5ほ.5 E5お.5 D5が1 | E5ま.5 r.25 F5て.25 E5い.5 D5た1.5 r1",
    "木の実の糸": "A4ゆ.5 D5び.5 E5お1 r.25 C5お.25 r.25 D5て.25 E5も.5 r.5 | G5た.5 F5り.5 E5な.5 D5く.5 D5て1 r1 | r4 | C5き.25 C5の.25 E5み.5 E5に.5 r.5 E5い.5 G5と.5 F5お.5 E5と.5 | F5お.5 E5し.5 D5た.5 D5ら.5 r.5 A4く.25 D5び.25 E5か.5 F5ざ.5 | E5り1 r.5 E5で.5 D5き.5 B4る.5 D5こ.5 E5ろ.5 | "
                "~1 r1 C5う.5 E5め.5 F5が.5 E5さ.5 | D5く.5 r.5 B4ろ.25 B4く.25 D5じゅ.5 D5う.5 B4や1 " + UP,
    "七十夜": HK + " | C5て1 r.5 A4と.25 C5び.25 D5ら.25 E5の.75 r.25 E5む.25 E5こ.5 | D5お.25 E5に.75 r.25 B4い.25 D5き.5 E5が.5 D5き.25 E5こ.25 G5え.5 E5る.5 | r1.5 C5あ.5 E5け.25 F5て.75 r.5 F5し.25 E5ま.25 | G5お.75 D5お.5 r.25 D5い.25 E5ま.5 r.25 F5す.25 F5ぐ.25 E5に.5 D5で.5 | E5も.75 r.25 C5や.25 D5く.25 E5そ.25 D5く.25 E5な.5 G5ん.25 E5て.75 r.5 | D5も.5 D5お.5 r.25 B4い.25 D5ら.5 E5な.5 D5い1 " + UP + " | "
             "E5え.75 A5て1.25 r.5 G5か.25 E5ぞ.25 D5え.75 E5て.25 | ~1 r.5 C5な.5 D5な.5 E5じゅ.5 G5う.5 D5や.5 | ~1 r.5 A4あ.25 C5な.25 D5た.25 E5の.75 r.5 E5た.5 | D5め.25 E5に.75 r.5 B4べ.5 D5に.5 E5お.5 G5さ.5 E5す.5 | ~1 r.5 C5あ.5 E5と.5 r.25 E5さ.25 F5ん.25 F5じゅ.25 E5う.5 | D5で1 r.25 D5あ.25 E5え.5 G5る.75 F5か.5 E5ら.75 | ~.5 r.5 C5は.25 D5や.25 E5く.5 r.5 C5は.25 D5や.25 E5く1 | r.5 E5よ.5 D5る.5 C5に.5 E5な.5 A5れ1.5",
    "八十夜": R4 + " | " + R4,
    "九十夜": "r.5 A4こ.5 C5の.25 C5ご.25 E5ろ1 r.5 C5あ.25 C5な.25 D5た.5 | E5の.5 r.5 B4せ.5 D5き.5 E5が.5 r.25 D5き.25 E5こ.25 D5え.25 B4る.5 | ~1 r.5 A4も.5 D5お.5 r.25 D5い.25 E5い.25 F5の.25 E5と.5 | r.5 C5い.5 C5い.5 B4か.5 A4け.5 B4て1.5 | "
             "r.5 A4の.5 C5み.5 C5こ.5 E5ん.25 E5で1.25 r.5 | E5く.5 E5じゅ.5 D5う.5 B4や1.5 r1 | r.5 A4あ.5 D5と.5 r.25 D5す.25 E5こ.25 F5し.25 E5で1 r.5 | D5あ.5 E5え.5 E5る.5 D5の.5 E5に1 r1",
    "あといくつ": "r1 C5あ.25 D5と.25 r.5 E5な.5 E5な.5 C5つ1 | r1 D5む.5 r.25 E5つ1.25 r1 | r1 E5い.5 E5つ.5 C5つ1 r1 | r1 E5よ.5 r.25 G5つ1.25 r1 | r1 F5み.5 r.25 E5つ1.25 r1 | r1 G5ふ.5 G5た.5 E5つ1 r1 | r1 A5ひ.5 A5と.5 G#5つ2",
    "百夜め": "r4 | r.5 E4お.5 F4と.5 A4が.5 B4し.5 C5な.5 B4い.5 A4は.25 C5し.25",
    "走って": "E5て.75 A5え1.25 r.5 G5は.25 E5し.25 D5て.75 E5え.25 | ~1 r.5 C5ゆ.5 D5き.5 E5お.5 G5は.25 E5し.25 D5て.5 | C5え1 r.5 A4あ.25 C5し.25 C5あ.25 D5と.25 E5が.5 r.5 E5は.25 D5ん.25 | E5ぶ.5 D5ん.25 E5で.75 r.25 B4き.25 D5え.5 E5て.5 G5い.5 E5る.5 | ~.5 r1 C5ゆ.5 E5き.25 F5の.75 r.25 F5な.25 E5か.5 | G5に.75 r.25 D5て.25 D5の.25 E5ひ.5 F5ら.5 r.25 E5ひ.25 D5と.5 E5つ.5 | "
             "~.5 r.25 C5さ.25 D5い.25 E5ご.25 G5の.75 r.25 E5き.25 E5の.25 D5み.5 C5お.5 | r.25 B4に.25 D5ぎ.25 r.25 E5て1 D5い.5 B4た1 A4お.25 C5き.25 | "
             "E5て.75 A5え1.25 r.5 G5お.25 E5き.25 D5て.75 E5え.25 | ~1 r.5 C5と.5 D5わ.5 E5あ.5 G5い.5 D5て.5 | C5い.25 D5ま.25 E5す1 r.5 A4も.5 C5お.5 r.25 D5や.25 E5く.5 | D5そ.25 E5く.25 E5な.5 D5ん.25 E5て.75 r.25 B4い.25 D5い.5 E5の1 | ~.5 r.5 C5た.25 r.25 E5た.5 r.25 E5ひ.25 F5と.25 F5つ.25 E5の1 | r.25 D5よ.25 E5る.5 G5お.75 r.25 D5の.25 E5こ.25 F5し.5 E5て1 | ~.5 r.5 C5ゆ.25 D5め.25 E5に.5 r.25 C5か.25 D5よ.25 r.25 E5て1 | r.5 E5く.5 E5る.5 D5の.5 C5で.5 D5す.5 E5か1",
    "わたしが通います": "r4 | r.5 B4こ.5 B4ん.25 D5や.5 E5か.25 E5ら1 r.5 B4わ.25 B4た.25 | D5し.5 E5が.5 r.5 A4か.5 D5よ.5 C5い.25 D5ま.25 A4す1 | r4 | r1 E4ゆ.5 A4き.5 B4の.5 C5と1 B4お.5 | r.5 A4ひ.5 C5と.5 E5つ1 r.5 C5た.5 B4た.5 | A4き.5 B4ま.5 B4す2 r1 | r4"}
NOTES = k.sung(SING); k.lead(NOTES); INS = {4, 5, 9, 11, 0}      # 箏の音のならび（ミ・ファ・ラ・シ・ド）
_vo = k.voice
def voice_(c, reg="mid", lo=55, hi=74, n=4, root=False, avoid=()):
    """長7の和音では根音を、短9の和音では9度を、上の方で鳴らさない（ほかのパートと、半音でぶつかるから）"""
    r, q, nm, bs = split_(c); return _vo(c, reg, lo, hi, n, root, tuple(avoid) + tuple((r + x) % 12 for x in {"maj7": (11,), "maj9": (11,), "m9": (3,)}.get(nm, ())))
k.voice = voice_
# ============ 道具 ============
RG = np.random.default_rng(72); HOLD = "O_______________"
def H2(b): return HOLD if len(k.cs(b)) == 1 else "O_______O_______"
def dr(st, b, v=1.0, **K): s.dr(st, b, v=v, **K)
def ch(st, b, pat, v, n=4, lo=57, hi=76, gate=.95, **o): k.comp(st, b, pat, v=v, reg=o.pop("reg", "ss"), n=n, lo=lo, hi=hi, gate=gate, **o)
GS = {"Am": "x-0-2-2-1-0", "Am7": "x-0-2-0-1-0", "F": "1-3-3-2-1-1", "Fmaj7": "x-x-3-2-1-0", "Esus4": "0-2-2-2-0-0", "Bm7b5": "x-2-3-2-3-x", "E7b9": "0-2-0-1-0-1", "Dm9": "x-5-7-5-6-5", "Dm7": "x-5-7-5-6-5", "G": "3-2-0-0-0-3", "Cmaj7": "x-3-2-0-0-0", "Em7": "0-2-2-0-3-0", "E7sus4": "0-2-0-2-0-0", "E7": "0-2-0-1-0-0", "C/E": "0-3-2-0-1-0", "C": "x-3-2-0-1-0"}
PW = {"Am": "5-7-7-5-x-x", "Am7": "5-7-7-5-x-x", "F": "1-3-3-2-x-x", "Fmaj7": "1-3-3-2-x-x", "Esus4": "0-2-2-2-x-x", "Bm7b5": "x-2-3-4-3-x", "E7b9": "0-2-2-1-x-x", "Dm9": "x-5-7-7-6-x", "Dm7": "x-5-7-7-6-x", "G": "3-5-5-4-x-x", "Cmaj7": "x-3-5-5-5-x", "Em7": "0-2-2-0-x-x", "E7sus4": "0-2-2-2-x-x", "E7": "0-2-2-1-x-x", "C/E": "0-3-2-0-x-x", "C": "x-3-5-5-5-x"}
for D_x in (GS, PW):
    for c_ in {c for v in CH.values() for c in v.split()}: assert {(GT.TU[6 - i] + int(f)) % 12 for i, f in enumerate(D_x[c_].split("-")) if f != "x"} <= set(pcs(c_)), (c_, D_x[c_])
gl, gr, ac, af, ld, am = (s.gtr(n, 7200 + i) for i, n in enumerate(("gl", "gr", "ac", "af", "ld", "am")))
def strum(g, b, pat, v, D=GS, sp=.010):
    """かき鳴らし。1回ごとに、鳴らす弦の数と強さを変える"""
    q = k.cs(b); w = 16 // len(q)
    for i, c in enumerate(q):
        sh = D[c]; L = sorted(g.fr(sh), reverse=True); I = [j for j, x in enumerate(pat) if x != "." and i * w <= j < (i + 1) * w]
        for n, j in enumerate(I): x = pat[j]; nx = I[n + 1] if n + 1 < len(I) else (i + 1) * w; only = L if x == "D" else L[:4] if x == "d" and RG.random() < .5 else L[-4:]; g.strum(b * 4 + j / 4, (nx - j) / 4 * .98, sh, "D" if x in "Dd" else "U", v * {"D": 1.08, "d": .86, "u": .74}[x] + RG.normal(0, 2), sp, only=only)
def lick(g, b, t, v=92, lo=1, hi=3, near=9):
    """音:長さ。^ 全音チョーキング（上げたまま）、/ 下からすべって入る"""
    q = b * 4.0
    for w in t.split():
        n, d = w.split(":"); d = float(d); m = n.rstrip("^/")
        if m != "r":
            p = n2m(m); st, f = min(((x, p - GT.TU[x]) for x in range(lo, hi + 1) if 0 <= p - GT.TU[x] <= 22), key=lambda y: abs(y[1] - near)); near = .6 * near + .4 * f; a = v + (6 if q % 1 < .01 else 0) + RG.normal(0, 2)
            if "/" in n: g.note(q, .1, st, max(0, f - 2), v - 14); g.note(q + .1, d * .98 - .1, st, f, a)
            elif "^" in n: g.note(q, d * .98, st, f - 2, v + 3, 2, .12)
            else: g.note(q, d * .98, st, f, a)
        q += d
def arp(g, b, order, v, step=.5, L=2.2):
    q = k.cs(b); w = len(order) // len(q)
    for i, x in enumerate(order):
        if x == ".": continue
        f = g.fr(GS[q[min(len(q) - 1, i // w)]]); on = sorted(f, reverse=True); up = on[-4:]; st = on[0] if x == "0" else up[(int(x) - 1) % len(up)]; g.note(b * 4 + i * step, min(L, (i // w + 1) * w * step - i * step), st, f[st], v + (8 if i % 4 == 0 else 0) + RG.normal(0, 3))
# ---- 箏の弾き方 ----
def koto(b, t, v=96, st="ko", ring=1.6):
    """音:長さ。+ 1オクターブ下を同時に（合わせ爪）、* 同じ音を細かく（すくい爪で往復）、' 半音か全音上から落ちる飾り。弦は、つぎの音が鳴っても、しばらく鳴りつづける"""
    q = b * 4.0
    for w in t.split():
        n, d = w.split(":"); d = float(d); m = re.sub(r"[+*']", "", n)
        if m != "r":
            p = n2m(m); a = v + (7 if q % 1 < .01 else 0) + RG.normal(0, 3)
            if "*" in n: [s.add(st, q + j * .125, .3, p, v - 16 + 14 * j / max(1, d / .125) + (4 if j % 2 == 0 else -4)) for j in range(int(d / .125))]
            else:
                if "'" in n: g = next(p + x for x in (1, 2, 3) if (p + x) % 12 in INS); s.add(st, q - .06, .09, g, a - 18)
                s.add(st, q + RG.normal(0, .004), max(d, min(ring, d + 1.0)), p, a)
                if "+" in n: s.add(st, q + .012, max(d, 1.2), p - 12, a - 8)
        q += d
def nagashi(beat, hi, lo, dur, v=90, st="ko", up=False):
    """流し爪: 弦を、はしからはしまで、すべらせる"""
    S = [p for p in range(n2m(lo), n2m(hi) + 1) if p % 12 in INS]; S = S if up else S[::-1]; u = np.linspace(0, 1, len(S)) ** (.85 if up else 1.15)
    for j, p in enumerate(S): s.add(st, beat + dur * u[j], 1.4, p, v - 14 + 16 * j / len(S) + RG.normal(0, 3))
def karp(b, order, v, st="k3", lo=64, hi=84, n=5, step=.25, L=.9):
    """和音の中の音を、箏で細かくばらす（数字＝下から何番目）"""
    for i, x in enumerate(order):
        if x == ".": continue
        q = b * 4 + i * step; V = sorted(k.voice(k.at(q + 1e-6), "karp", lo, hi, n)); p = V[int(x) % len(V)] + (12 if int(x) >= len(V) else 0); s.add(st, q + RG.normal(0, .004), L, p, v + (8 if i % 4 == 0 else 0) - (5 if i % 2 else 0) + RG.normal(0, 3))
def lh(b, pat, v, st="pno", lo=28):
    for i, x in enumerate(pat):
        if x in ".-": continue
        L = 1
        while i + L < 16 and pat[i + L] == "-": L += 1
        c = k.at(b * 4 + i / 4 + 1e-6); r = k.rt(c, lo); s.add(st, b * 4 + i / 4, L / 4 * .98, r + {"r": 0, "R": 12, "5": 7 if (r + 7) % 12 in pcs(c) else 12}[x], v + (5 if i == 0 else -3) + RG.normal(0, 2))
# ============ 1. 戸をたたく音（箏ひとり → 太鼓） ============
B = AT["戸をたたく音"]
KM = ("A4+:.5 E5:.5 F5':.25 E5:.25 C5:.5 B4:.5 C5:.25 B4:.25 A4+:1", "F4+:.5 C5:.5 E5:.5 F5:.5 A5+:1 F5:.25 E5:.25 C5:.5", "E4+:.5 B4:.5 A4:.25 B4:.25 E5':1 F5:.25 E5:.25 B4:.5 A4:.5", "A4+:.75 B4:.25 C5:.5 E5:.5 A5+:1 A5*:1",
      "C6':.5 B5:.25 A5:.25 F5:.5 E5:.5 A5:.25 F5:.25 E5:.25 C5:.25 B4:.5 A4:.5", "C5:.25 E5:.25 F5:.5 A5:.5 C6+:.5 B5:.25 A5:.25 F5:.5 E5':1", "F5+:.5 E5:.25 F5:.25 A5:.5 B5+:.5 A5:.25 F5:.25 E5:.5 B4:1", "E5':.5 F5:.25 E5:.25 B4:.5 E4+:.75 r:1.75")
for i in range(8):
    b = B + i; koto(b, KM[i], 92 + i * 2); i >= 2 and ch("air", b, HOLD, 44 + i * 2, 3, 60, 77)
    if i >= 4: dr("kt", b, T4=("O.....o.O..o....", "O.....o.O.o.o...")[i % 2] if i < 7 else "O...............", K="O.......O......." if i < 7 else "O...............", v=.72 + (i - 4) * .06); s.add("sub", b * 4, 3.8, k.rt(k.ch(b), 26), 74 + i * 2); strum(ac, b, "D.......D......." if i < 7 else "D...............", 78 + i * 2); k.bl("bs", b, "r-------r-----5-" if i < 7 else "r---------------", 88 + i)
nagashi((B + 8) * 4 - 1.5, "C6", "E4", 1.1, 96)
# ============ 2・6. Aメロ ============
def groove(b, i, v, kit="kt", snare=True):
    j = i % 2; dr(kit, b, K=("O.....O...O.....", "O.....O...O...o.")[j], S=("....O..-....O...", "....O..-.-..O..-")[j] if snare else "................", H="x.x.x.x.x.x.x.x.", v=v)
def verse(B, two=False):
    for i in range(8):
        b = B + i; j = i % 2; v = two * 5
        k.bl("b2" if not two else "bs", b, ("r-----r---5---r-", "r-----r---R-5-i-")[j], 88 + i + v, gate=.95); s.add("sub", b * 4, 3.8, k.rt(k.ch(b), 26), 74 + i); arp(af, b, ("0.324.23", "03.4.232")[j], 78 + i); strum(ac, b, ("D...d.d.D...d.du", "D...d.d.D.d.d.du")[j], 68 + i + v) if i >= 4 or two else None; ch("pad", b, HOLD, 46 + i + v, 3, 55, 72)
        if not two: dr("pc", b, K=("o.....o...o.....", "o.....o...o...o.")[j], SS="....x.......x...", H="x.x.x.x.x.x.x.x." if i >= 4 else "................", v=.74 + i * .02)
        else: groove(b, i, .82 + i * .012); strum(gl, b, ("D.........D.....", "D.........D...d.")[j], 82 + i)
    # 箏は、歌の間（ま）で返事をする
    for i, t in ((1, "r:3.5 E5:.25 F5:.25"), (3, "r:3 A4:.25 B4:.25 C5:.25 E5:.25"), (5, "r:3 A5+:.5 F5:.25 E5:.25"), (7, "r:2.5 F5':.25 E5:.25 B4:.25 A4:.25 E4+:.5")) if not two else ((1, "r:2.5 E5':.25 F5:.25 A5:.5 E5:.5"), (3, "r:3 C5:.25 E5:.25 F5:.25 A5:.25"), (5, "r:3 E5*:1"), (7, "r:3 B4:.25 E5:.25 F5:.25 A5:.25")): koto(B + i, t, 92)
verse(AT["たわむれ"])
# ============ 3・7. Bメロ ============
def pre(B, two=False):
    for i in range(8):
        b = B + i; j = i % 2; v = i * 2 + two * 5
        if i == 7:
            [strum(g, b, "D.......D.......", 96 + two * 4, D) for g, D in ((gl, GS), (gr, PW), (ac, GS))]; k.bl("bs", b, "r-------r---....", 104); dr("kt", b, K="O.......O...O...", S="........o.o.oooo", T3="....O...........", T4="......O.........", v=.92); ch("pno", b, "O_______O___....", 88); ch("cho", b, "O_______O___....", 66, 3); s.add("sub", b * 4, 3.0, k.rt(k.ch(b), 26), 82)
            for st in ("gl", "gr", "ac"): k.cut(st, b * 4 + 3.25, b * 4 + 4)
            continue
        groove(b, i, .84 + i * .02); k.bl("bs", b, ("r---r-r---r---r-", "r---r-r---r-5-i-")[j], 94 + v); s.add("sub", b * 4, 3.8, k.rt(k.ch(b), 26), 78 + i); strum(ac, b, ("D..d..d.D..d.d.u", "D..d..d.D.d.d.du")[j], 74 + v); strum(gl, b, "D.........D.....", 82 + v); i >= 4 and strum(gr, b, "D...............", 84 + v, PW); ch("pno", b, ("O__O__O___O_O___", "O__O__O_O___O_O_")[j], 76 + v, 4, 57, 76, .9); lh(b, "r-------R-------", 78 + v); ch("cho", b, HOLD, 46 + v, 3, 57, 74); karp(b, ("0.2.1.3.2.4.3.1.", "0.2.3.1.4.2.3.1.")[j], 66 + v * .6)
    koto(B + 2, "E5':.5 G5:.25 E5:.25 C5:.5 B4:.25 C5:.25 E5+:1 r:1" if not two else "G5':.5 E5:.25 G5:.25 C6+:.5 B5:.25 G5:.25 E5:1 r:1", 98)
pre(AT["十七夜"])
# ============ 4・8・13. サビ ============
KC, SN = ("O..O..O...O.O...", "O..O..O...O...O."), ("....O.......O...", "....O..-....O..-"); AP = ("D..D..D.D..D.du.", "D..D..D.D..Du.du"); WP = ("D..D..D...D.....", "D..D..D.........")
def full(b, i, lv, end=False):
    """全員。2小節で1まわり（3・3・4・6 の頭）。end＝まわりの終わり（休みを作る）"""
    j = i % 2; v = lv * 3; two = len(k.cs(b)) == 2; dr("kt", b, K=KC[j], S=SN[j] if not end else "....O.......oooo", H="x.x.x.x.x.x.x.x." if lv == 0 else "................", RD="................" if lv == 0 else "x.x.x.x.x.x.x.x.", v=.98 + lv * .02); dr("k2", b, K=KC[j], S="....O.......O...", v=.74 + lv * .06)
    k.bl("bs", b, (("r--r--r---5---r-", "r--r--r---R-5-i-") if not end else ("r--r--r-r-r-....",) * 2)[j], 104 + v); s.add("sub", b * 4, 1.9 if two else 3.8, k.rt(k.ch(b), 26), 84); two and s.add("sub", b * 4 + 2, 1.8, k.rt(k.ch(b, 1), 26), 84)
    strum(ac, b, AP[j] if not end else "D..D..D.D.......", 78 + v); strum(gl, b, WP[j] if not two else "D..D..D.D.......", 94 + v); strum(gr, b, ("D.........D.....", "D...............")[j] if not two else "D.......D.......", 96 + v, PW)
    ch("pno", b, ("O__O__O___O_O___", "O__O__O___O___O_")[j] if not end else "O__O__O_O_......", 86 + v, 4, 57, 76, .9); lh(b, "r-------R-------", 88 + v); ch("cho", b, H2(b), 60 + v * 2, 4); lv and ch("ss", b, H2(b) if not end else "O_______O___....", 78 + v)
    karp(b, ("0213241302134231", "0312413204132431")[j] if not end else "0213241302134...", 74 + v, L=.7)      # 箏が、ずっと細かく回る
def ends(n): return n in (7,)
B = AT["かぞえて"]; [full(B + i, i, 0, i in (7, 15)) for i in range(16)]; [s.hit("kt", (B + i) * 4, "C1" if i % 8 == 0 else "C2", 106) for i in (0, 4, 8, 12)]; s.dr("kt", B + 3, T3="............o.o.", T4=".............o.o", v=.8); s.dr("kt", B + 11, T2="........o.......", T3="..........o.....", T4="............o.oo", v=.84)
koto(B + 15, "r:2.5 A4:.25 C5:.25 E5:.25 A5:.25 C6':.5", 98)
# ============ 5. 雪の日 ============
B = AT["雪の日"]
for i, t in enumerate(("A5+:.5 E5:.25 F5:.25 E5':.5 C5:.5 B4:.25 C5:.25 E5:.5 A4+:1", "C6+:.5 A5:.25 B5:.25 A5':.5 F5:.5 E5:.25 F5:.25 A5:.5 C5+:1", "F5+:.5 E5:.25 F5:.25 A5':.5 F5:.5 E5:.25 C5:.25 A4:.5 D5+:1", "E5*:1 F5':.5 E5:.5 B4+:1 r:1")):
    b = B + i; koto(b, t, 104); groove(b, i, 1.0); dr("k2", b, K=KC[i % 2], S="....O.......O...", v=.76); s.dr("kt", b, T4="..........o.o.oo" if i % 2 else "................", v=.7); k.bl("bs", b, ("r--r--r---r-5-r-", "r--r--r---R-5-i-")[i % 2], 104); s.add("sub", b * 4, 3.8, k.rt(k.ch(b), 26), 84); strum(gl, b, ("D..D..D...D.....", "D..D..D.........")[i % 2], 96); strum(gr, b, "D.........D.....", 98, PW); strum(ac, b, AP[i % 2], 80); ch("cho", b, HOLD, 62, 4); lh(b, "r-------R-------", 86); ch("pno", b, "O__O__O___O_O___", 82)
s.hit("kt", B * 4, "C1", 108); nagashi((B + 3) * 4 + 3.0, "C6", "E4", .9, 98)
verse(AT["傘もささずに"], True); pre(AT["木の実の糸"], True)
B = AT["七十夜"]; [full(B + i, i, 1, i in (7, 15)) for i in range(16)]; [s.hit("kt", (B + i) * 4, "C1" if i % 8 == 0 else "C2", 110) for i in (0, 4, 8, 12)]; s.dr("kt", B + 3, T3="............o.o.", T4=".............o.o", v=.84); s.dr("kt", B + 11, T2="........o.......", T3="..........o.....", T4="............o.oo", v=.88)
# ============ 9. 八十夜（箏とギターの、かけ合い） ============
B = AT["八十夜"]
KS = {0: "A5+:.5 C6:.25 B5:.25 A5':.5 E5:.5 F5:.25 E5:.25 C5:.25 B4:.25 A4+:1", 2: "E5':.5 G5:.25 A5:.25 C6+:.5 A5:.5 G5:.25 E5:.25 C5:.25 E5:.25 G5+:1", 4: "C6':.25 B5:.25 A5:.25 E5:.25 C6:.25 B5:.25 A5:.25 E5:.25 F5:.25 E5:.25 C5:.25 A4:.25 E5*:1", 6: "D5+:.25 F5:.25 A5:.25 C6:.25 A5:.25 F5:.25 D5:.25 F5:.25 A5*:1 F5:.5 D5:.5"}
GSO = {1: "C5/:.5 F5:.5 A5^:1 F5:.5 E5:.5 C5:1", 3: "D5/:.5 G5:.5 B5:1 A5:.25 G5:.25 E5:.5 D5:1", 5: "F5/:.5 A5:.5 C6:1 A5:.5 F5:.5 E5:1", 7: "E5:.5 G#5:.5 B5:.5 D6:.5 B5:.5 G#5:.5 E5:1"}
for i in range(8):
    b = B + i; j = i % 2; dr("kt", b, K=KC[j], S=SN[j], RD="x.x.x.x.x.x.x.x.", v=1.0); dr("k2", b, K=KC[j], S="....O.......O...", v=.8); k.bl("bs", b, ("r--r--r---5---r-", "r--r--r---R-5-i-")[j], 108); s.add("sub", b * 4, 3.8, k.rt(k.ch(b), 26), 86); strum(gl, b, WP[j], 96); strum(gr, b, "D.........D.....", 98, PW); strum(ac, b, AP[j], 80); ch("cho", b, HOLD, 64, 4); lh(b, "r-------R-------", 88); ch("ss", b, HOLD, 76)
    i in KS and koto(b, KS[i], 108); i in GSO and lick(ld, b, GSO[i], 104)
koto(B + 7, "E4+:.5 G#4:.5 B4:.5 D5:.5 B4:.5 G#4:.5 E4+:1", 88)
s.hit("kt", B * 4, "C1", 112); s.hit("kt", (B + 4) * 4, "C1", 108); s.dr("kt", B + 7, S="........o.o.oooo", T4="............o.o.", v=.92)
# ============ 10. 九十夜（箏と声） ============
B = AT["九十夜"]
KQ = ("F4+:1 C5:.5 E5:.5 A4:1 C5:1", "E4+:1 B4:.5 D5:.5 G4:1 B4:1", "D5+:1 A4:.5 F5:.5 E5:1 C5:1", "A4+:1 E5:.5 C5:.5 B4:1 r:1", "F4+:1 C5:.5 A4:.5 E5:1 C5:1", "E4+:1 G4:.5 B4:.5 D5:1 B4:1", "D5+:1 F5:.5 A4:.5 C5:1 E5:1", "E4+:1 A4:.5 B4:.5 E5':2")
for i in range(8): b = B + i; koto(b, KQ[i], 74 + i * 2, ring=2.4); ch("air", b, HOLD, 48 + i * 2, 3, 60, 77); s.add("sub", b * 4, 3.8, k.rt(k.ch(b), 26), 62 + i * 2); i >= 4 and ch("cho", b, HOLD, 38 + i * 2, 3, 57, 74); lick(am, b, ("C5:4", "B4:4", "A4:4", "C5:2 B4:2", "A4:4", "G4:4", "F5:4", "E5:2 D5:2")[i], 78, near=8)
# ============ 11. あといくつ（1小節に、1つずつ、へる。鳴るものは、1つずつ、ふえる） ============
B = AT["あといくつ"]
for i in range(7):
    b = B + i; w = i * 4; h = "O_______________" if i < 6 else "O_______O_______"
    dr("kt", b, K="O...............", T4="....o...o...o..." if i < 3 else "....o...o...o.o." if i < 6 else "....o.o.o.o.oooo", v=.68 + i * .055); s.add("sub", b * 4, 3.8, k.rt(k.ch(b), 26), 74 + i * 2); koto(b, ("C5*:4", "D5*:4", "E5*:4", "G5*:4", "A5*:4", "B5*:4", "A5*:2 G#5*:2")[i], 76 + w); ch("cho", b, h, 48 + w, 4)
    i >= 1 and k.bl("bs", b, "r-r-r-r-r-r-r-r-", 86 + w); i >= 2 and strum(ac, b, "D.d.d.d.D.d.d.d.", 70 + w); i >= 3 and strum(gl, b, "D.......D.......", 82 + w); i >= 4 and strum(gr, b, "D.......D.......", 84 + w, PW); i >= 4 and dr("kt", b, S="....o.......o..." if i == 4 else "....o...o...o.o." if i == 5 else "o.o.o.o.oooooooo", v=.7 + (i - 4) * .1); i >= 3 and ch("ss", b, h, 68 + w)
k.quiet((B + 7) * 4 - .12, (B + 9) * 4, keep=())      # 百夜め: 音がしない
# ============ 13. 走って（戸をたたく音は、もうない） ============
B = AT["走って"]; [full(B + i, i, 2, i in (7,)) for i in range(16)]; [s.hit("kt", (B + i) * 4, "C1", 114) for i in (0, 4, 8, 12)]; s.add("imp", B * 4, 3.5, 36, 108); s.dr("kt", B + 3, T3="............o.o.", T4=".............o.o", v=.88); s.dr("kt", B + 11, T2="........o.......", T3="..........o.....", T4="............o.oo", v=.92); s.dr("kt", B + 15, S="....o...o.o.oooo", v=.9)
for i, t in ((3, "r:2.5 B4:.25 D5:.25 G5:1"), (9, "r:1 C5:.5 E5:.5 G5/:2"), (11, "r:2.5 E5:.5 G5:.5 B5:.5")): lick(ld, B + i, t, 100)
k.cut("gl", (B + 16) * 4 - .1, 1e9); k.cut("gr", (B + 16) * 4 - .1, 1e9)
# ============ 14. わたしが通います ============
B = AT["わたしが通います"]; KE = ("F4+:1 C5:.5 E5:.5 A5':2", "E4+:1 B4:.5 D5:.5 G5:2", "D5+:1 A4:.5 F5:.5 E5:2", "A4+:.5 E5:.5 F5':.25 E5:.25 C5:.5 B4:.5 C5:.25 B4:.25 A4+:1", "A4+:1 E5:.5 C5:.5 B4:1 A4:1", "F4+:1 C5:.5 A4:.5 E5:2", "E4+:1 B4:.5 A4:.5 E5':2", "A4+:3 r:1")
for i in range(8): b = B + i; koto(b, KE[i], 80 - i, ring=3.0); i < 7 and ch("air", b, HOLD, 46, 3, 60, 77); s.add("sub", b * 4, 3.6, k.rt(k.ch(b), 26), 62)
# ============ 戸をたたく音（計算の音） ============
KNOCK = [b * 4.0 for b in range(99)] + [(AT["わたしが通います"] + 7) * 4 + 3.0]; assert len(KNOCK) == 100
def fx():
    """木の戸を、1回たたく音。手の骨の「コ」と、板の鳴り「ン」。100回とも、少しずつちがう"""
    o = np.zeros((int(s.dur * SR), 2), np.float32); R = np.random.default_rng(99)
    for j, q in enumerate(KNOCK):
        n = int(.6 * SR); t = np.arange(n) / SR; y = np.zeros(n); d = 1 + R.normal(0, .012)
        for f, a, tau in ((236, 1.0, .060), (412, .85, .045), (655, .55, .030), (1130, .38, .016), (1890, .22, .009)): y += a * np.sin(2 * np.pi * f * d * t + R.uniform(0, 1)) * np.exp(-t / (tau * R.uniform(.9, 1.15)))
        y += eq((R.normal(0, 1, n) * np.exp(-t / .004))[:, None].astype(np.float32), hpf(500), lpf(5200))[:, 0] * 1.1; y *= np.minimum(1, t / .0006); y = y / np.abs(y).max(); sec_ = k.where(q)[0]
        g = {"intro": .9, "verse": .62, "pre": .55, "chorus": .5, "solo": .5, "bridge": .72, "build": .8, "outro": 1.0}[KIND[sec_]] * (.5 if j < 99 else .62); i = int(s.sec(q) * SR); m = min(n, len(o) - i); o[i:i + m] += (y[:m, None] * np.array([1.0, .8]) * g).astype(np.float32)
    return o
# ============ 調声 ============
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); K = KIND.get(n, "verse"); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]; mk = ""
    if K in ("chorus", "build") or (K == "pre" and q >= 24) or (n == "百夜め" and q >= 7.4):
        if L >= .75 or x["head"]: mk += "!"
        if up and x["midi"] >= x["prev"] + 5 and L >= .5: mk += "/"
        return mk + ("~" if L >= 1.2 else "")
    if K in ("bridge", "outro"): return ("?" if L <= .25 and not x["head"] else "") + ("/" if up and x["midi"] >= x["prev"] + 4 and L >= .9 else "") + ("~" if L >= 1 else "")
    return ("!" if x["head"] else "?" if L <= .25 else "") + ("/" if up and x["midi"] >= x["prev"] + 4 and L >= .5 else "") + ("~" if L >= 1 else "")
VX = k.vox(); VX.N["voc"] = NOTES; PCS = lambda b, d=0: [x for x in pcs(k.at(b)) if not (k.at(b).split("/")[0].endswith(("9", "maj7")) and x == split_(k.at(b))[0] and d >= .6)] or pcs(k.at(b)); UPT = ((3, 0), (4, 0), (5, .8), (7, 2), (8, 1.2), (9, 1.2))
CHO3 = ("かぞえて", "七十夜", "走って"); CN = [e for e in NOTES if k.where(e[0] + .52)[0] in CHO3]; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN
VX.N["voc2"] = sorted(sum((VX.under(NOTES, PCS, AT[n] * 4 - .52, FIN(n)) for n in CHO3), []) + VX.under(NOTES, PCS, (AT["木の実の糸"] + 4) * 4, FIN("木の実の糸") - 1) + VX.under(NOTES, PCS, (AT["あといくつ"] + 3) * 4, FIN("あといくつ"))); VX.N["voc3"] = sorted(VX.under(NOTES, PCS, (AT["七十夜"] + 8) * 4 - .52, FIN("七十夜"), up=True, table=UPT) + VX.under(NOTES, PCS, AT["走って"] * 4 - .52, FIN("走って"), up=True, table=UPT))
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
    W = lambda n: not only or n in only; DY = k.dyn({"たわむれ": (-.18, -.04), "十七夜": (-.06, .14), "かぞえて": (.14, .24), "傘もささずに": (-.12, .04), "木の実の糸": (0, .18), "七十夜": (.2, .3), "九十夜": (-.34, -.14), "あといくつ": (-.1, .36), "百夜め": (-.3, -.1), "走って": (.28, .4), "わたしが通います": (-.36, -.24)})
    if W("voc"): VX.sing("voc", NOTES, "clear", tune, {"verse": 9, "pre": 11, "chorus": 14, "bridge": 11, "build": 12, "outro": 11}, DY, more=dict(human=.2, hCons=1.7))
    if W("dbl1"): VX.sing("dbl1", CN, "clear", tune, {"chorus": 9}, [], human=.42, more=SV_(.2, .985))
    if W("dbl2"): VX.sing("dbl2", CN, "clear", tune, {"chorus": 9}, [], human=.42, more=SV_(.2, 1.02))
    if W("voc2"): VX.sing("voc2", VX.N["voc2"], "clear", lambda x: "", {"chorus": 8}, [], human=.3, more=SV_(.45, .97))
    if W("voc3"): VX.sing("voc3", VX.N["voc3"], "clear", lambda x: "", {"chorus": 8}, [], human=.35, more=SV_(.5, 1.05))
k.melodize(NOTES)
# ============ 混ぜる ============
LOUD = {"戸をたたく音": -16.5, "たわむれ": -15.6, "十七夜": -13.8, "かぞえて": -11.9, "雪の日": -12, "傘もささずに": -14, "木の実の糸": -13.2, "七十夜": -11.6, "八十夜": -11.6, "九十夜": -18, "あといくつ": -13.6, "百夜め": -24, "走って": -11.1, "わたしが通います": -19}
KTGT = [-6, 0, -1.5, -2.5, -2.5, -3.6, -5.6, -9, -14.5]; TOP = 0.0; MONO = 130; KICKS = ("kt",); BASSES = ("bs", "b2"); LEADS = {"*": ["ko"], "八十夜": ["ko", "ld"]}; SKIP = ("mel", "imp", "bell"); FADE = 3.0; RAMP = .02; LUFS = -12.8; DESC = "仮（重音テトの、箏とギターの和風ロック。1小節が1つの夜。九十九小節めまで、毎小節1回だけ、戸をたたく音が鳴る）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    return {"kt": d(lv=-16.5, tr=(3, -1), peak=14.5, rm=-19, pl=-25), "k2": d(lv=-23.5, rm=-29, pl=-32), "pc": d(lv=-23.5, w=1.1, rm=-24, pl=-24), "bs": d(lv=-16, eq=[H(38), ("pk", 230, -1.5, 1), ("pk", 850, 2, .8)], comp=(3, 2.3, 16, 140), peak=14, duck=1, rm=-28), "b2": d(lv=-18, eq=[H(34), ("pk", 230, -1.5, 1)], comp=(3, 2.2, 16, 140), peak=14, duck=1, rm=-26), "sub": d(lv=-25, eq=[H(25), ("lpf", 900)], duck=2),
        "gl": d(lv=-21, eq=[H(120), ("pk", 260, -2, 1)], w=.45, pan=-.8, rm=-24, pl=-25, **vk(2500, 5)), "gr": d(lv=-21.5, eq=[H(98), ("pk", 300, -2, 1), ("pk", 3200, -1.5, 1), ("hs", 9000, -1.5)], w=.45, pan=.8, rm=-25, pl=-26, **vk(2500, 5)), "ac": d(lv=-25, eq=[H(180), ("pk", 230, -2.5, 1), ("hs", 7500, -1)], w=1.2, rm=-25, pl=-25, **vk(2700, 3)), "af": d(lv=-22, eq=[H(110), ("pk", 220, -2, 1), ("hs", 7500, -1)], w=1.0, pan=-.3, rm=-22, pl=-20, hl=-23, **vk(2500, 2)), "ld": d(lv=-19, eq=[H(180), ("pk", 3000, -1.5, 1), ("hs", 7000, -2)], pan=.3, w=.8, rm=-24, pl=-18, hl=-20), "am": d(lv=-23, eq=[H(180)], w=1.1, pl=-15, hl=-14),
        "ko": d(lv=-17.5, eq=[H(150), ("pk", 420, -1.5, 1)], comp=(4, 2, 8, 120), pan=.1, w=1.0, rm=-22, pl=-17, hl=-18, au={"九十夜": 1, "わたしが通います": 1, "あといくつ": -2}, **vk(2600, 2)), "k3": d(lv=-23, eq=[H(260), ("pk", 420, -1.5, 1), ("hs", 7500, -1.5)], pan=-.35, w=1.0, rm=-23, pl=-19, hl=-23, duck=1, **vk(2700, 4)),
        "pno": d(lv=-23, eq=[H(55), ("pk", 300, -2, 1), ("pk", 3200, 1, 1)], comp=(4, 2, 14, 140), w=.95, duck=.6, rm=-23, pl=-23, hl=-26, **vk(2100, 3)), "ss": d(lv=-27, eq=[H(230), ("pk", 400, -2, 1), ("hs", 8000, -3)], w=1.2, duck=2, pl=-22, hl=-25, **vk(2300, 4)), "cho": d(lv=-26.5, eq=[H(210)], w=1.25, hl=-17, duck=1, **vk(2000, 3)), "pad": d(lv=-27, eq=[H(130), ("pk", 300, -1.5, 1)], w=1.2, hl=-17, **vk(1800, 2)), "air": d(lv=-27.5, eq=[H(240)], w=1.3, hl=-14), "imp": d(lv=-19, w=1.1, hl=-16), "fx": d(lv=-19, rm=-17, pl=-20, hl=-17, keep=1), "_verbduck": dict(pl=1.5, hl=1.5, rm=.5)} | ({} if vocal else {"mel": d(lv=-18, pl=-16, hl=-19)})
VOX = dict(vx=VX, main="voc", duo=[("dbl1", -10.5, -.85, .2), ("dbl2", -10.5, .85, .2)], hold=2.2, bright=0, air=-16.5, back=[("voc2", 7.5, .75), ("voc3", 9, .85)], target={"*": 1.4, "たわむれ": 2, "十七夜": 1.8, "傘もささずに": 1.8, "木の実の糸": 1.8, "九十夜": 2.6, "あといくつ": 2.0, "わたしが通います": 2.6}, plate={"*": -18, "九十夜": -14, "百夜め": -15, "わたしが通います": -14}, hall={"*": -24, "九十夜": -17, "百夜め": -17, "わたしが通います": -16})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
songrun.main(globals())
