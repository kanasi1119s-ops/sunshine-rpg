#!/usr/bin/env python3
# 【止めた曲・未完成・送っていない】2026-12-28 15:09「強いて言うなら、編曲のレベルが低い」を受けて止めた。混ぜるところまでできている。使うときは、流れと編曲から作り直す
# U17-69「贋作」（仮）— 重音テト（ウィスパー）の、ナイロンギターのダンスポップ（3・3・2 のリズム）。108・イ短調 → 最後はイ長調。118小節・約4分25秒。
# 2026-12-28 人間「とりあえず、明日の深夜2時まてひたすら曲作って。」（題材・ジャンル・歌詞は、こちらで決めた）。12-26「もっとドラマティックな歌にして欲しい」・新しい音のポップロックの依頼（恋愛でキュンキュンする、熱い話）を思い出して作った
# 物語: だれの筆でも描ける、贋作（にせものの絵）の画家。三百年前の青を練り、死んだ人の手つきをまねる。だれにも、ばれない。でも、どの絵の人も、きみの顔になる。
#   きみの仕事は、にせものを見分けること。三百年前の絵の前で、きみの指が止まる。「どうして わたしが ここに いるの」。ばれてもいい。きみにだけは、見ぬかれたい。
#   署名をする場所に、はじめて、自分の名を書いた。手がふるえて、ゆがんだ名前。にせものだらけの人生で、好きなことだけ、うそじゃない。
# この曲だけのもの:
#   ① 「にせもの」（サビ）と「へたくそ」（最後のサビ。はじめて自分の手で描く）は、同じ節。ちがうのは、和音の3度の音だけ、半音（イ短調 → イ長調）。にせものと、ほんものの差は、それだけ
#      最後の1行「うそじゃない」は、伴奏が止まって、声だけ。「ない」で、全員が帰ってくる（はじめはサビの頭も最後も「ほんもの」だったが、高い音の「ほ」「ん」は、歌うと聞き取れないので、やめた）
#   ② 場面ごとに、ちがう画家の描き方をまねる。前奏＝点描（サビの節を、6つの楽器に1音ずつばらまく。点が、だんだんふえて、絵になる）・2番＝印象派（輪かくが、ひびきの中でにじむ）・「ばらばら」＝キュビズム（小節を 3・5・4・4 に切って、ならべかえる）
#   ③ 「一本の線」では、だれのまねもしない。ナイロンギター1本と、声だけ
# 使わないもの: クラップ・上がっていく効果音・やまびこ・歌をなぞるリード・オーケストラの楽器・ジャズの弾き方・まるいプラック（ポコポコ鳴る音）
# 使い方: python3 u17_69_gansaku.py sing [voc・dbl1・dbl2・voc2・voc3] | render [パート…] | mix 出力.flac [bgm] | scenes 曲.flac | loo 場面 | clash | json 出力.json
from pk_lib import *
TITLE = "贋作（仮）"; BPM = 108
SC = [("点描", 8), ("三百年前の青", 8), ("だれの筆でも", 8), ("にせもの", 16), ("額縁", 4), ("しずかな目", 8), ("ここにいる", 8), ("ばれてもいい", 16), ("ばらばら", 8), ("一本の線", 8), ("ほんもの", 20), ("署名", 6)]
KIND = {"点描": "intro", "三百年前の青": "verse", "だれの筆でも": "pre", "にせもの": "chorus", "額縁": "solo", "しずかな目": "verse", "ここにいる": "pre", "ばれてもいい": "chorus", "ばらばら": "bridge", "一本の線": "bridge", "ほんもの": "chorus", "署名": "outro"}
k = Kit(BPM, SC, KIND, "/tmp/song69", seed=69, tail=5.0); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z
for n, p in dict(kt=20, pc=21, dr=1, sub=36, bs=40, b2=29, ny=58, nl=58, nr=58, pno=62, fe=67, pad=84, cho=86, og=76, am=53, cl=42, ss=79, pop=115, oj=91, d1=73, d2=99, d3=83, d4=93, d5=81, bell=83, grn=96, mel=88).items(): s.use(n, p)
s.use("ss", 79, opt=dict(pump=0, close=1)); s.use("d5", 81, opt=dict(echo=0))
V1 = "Am9|Bbmaj7|Am9|Gm7 C9|Fmaj7|E7b9|Am9|E7b9"; PR = "Dm9|Em7|F6|G6|Bbmaj7|Bbmaj7|E7sus4|E7b9"; CB = "Am9|Fmaj7|C|G6/B|Bbmaj7|Fmaj7/A|Dm9|E7b9|Am9|Fmaj7|C|E7/G#|Fmaj7|Bbmaj7|E7b9|Am9"
k.chords({"点描": CB.split("|E7b9|")[0] + "|E7b9", "三百年前の青": V1, "だれの筆でも": PR, "にせもの": CB, "額縁": "Am9|Fmaj7|Bbmaj7|E7b9", "しずかな目": V1, "ここにいる": PR, "ばれてもいい": CB, "ばらばら": "Fmaj7|Bbmaj7|Gm7|C9|Fmaj7|Bbmaj7|E7sus4|E7b9", "一本の線": "Am9|Fmaj7|C|Em7|Dm9|Am9|Bm7b5|E7sus4",
          "ほんもの": "Aadd9|F#m7|C#m7|E/B|Bm9|D/A|Dmaj9|E9|Aadd9|F#m7|C#m7|E/G#|Dmaj9|Bm9|E9|Aadd9|Aadd9|F#m7|Dadd9|E9", "署名": "Aadd9|F#m7|Dadd9|E9|Aadd9|Aadd9"})
# ============ 歌（「~」＝前の小節の音をのばす。助詞の は・へ は わ・え。のばす「お」の段は お） ============
CHO1 = ("E5せ.5 D5も.5 C5の1.25 r.25 A4に.5 E5せ.5 D5も.5 | C5の.75 r.25 A4な.5 C5ま.25 C5え.25 D5の.5 E5な.25 E5い.25 G5て.5 E5で.5 | ~.5 r.5 G4ひゃ.25 G4く.25 C5ま.5 C5い.5 D5か.5 E5い.25 G5た.75 | r.25 E5き.25 E5み.5 D5の.5 C5よ.5 D5こ.5 C5が.5 B4お.5 A4に.5 | "
        "F5せ.5 E5も.5 D5の1.25 r.25 A4に.5 F5せ.5 E5も.5 | D5の.75 r.25 C5ば.5 C5れ.5 E5て.5 F5も.5 A5い1 | G5い1 r.5 F5き.5 F5み.5 E5に.5 D5だ.5 E5け.5 | D5わ.5 r.25 B4み.25 D5ぬ.5 F5か.5 E5れ.5 D5た.5 B4い.5 B4ど.5 | "
        "E5の.5 D5え.5 C5も1.25 r.25 A4ど.5 E5の.5 D5え.5 | C5も.75 r.25 A4お.5 C5な.25 C5じ.25 D5ひ.5 E5と.5 E5の.5 G5み.5 | G5ぎ.5 E5の.5 r.25 E5ほ.25 E5く.5 G5ろ.5 E5を.5 D5か.5 C5く.5 | D5せ.5 D5な.5 B4い1.5 r.5 B4さ.25 C5ん.25 D5びゃ.5 | "
        "E5く.5 F5ね.5 E5ん.5 C5の.5 r.5 C5う.5 E5そ.5 G5を.5 | F5つ.5 D5い.5 A5て1.5 r.5 F5わ.5 F5た.5 | E5し.5 D5わ.5 r.25 B4き.25 D5み.5 F5を.5 r.25 E5か.25 D5い.5 B4て.5 | C5い.5 A4た2.5 r1")
CHO2 = CHO1.replace("A4な.5 C5ま.25 C5え.25 D5の.5 E5な.25 E5い.25 G5て.5 E5で.5 | ~.5 r.5 G4ひゃ.25 G4く.25 C5ま.5 C5い.5 D5か.5 E5い.25 G5た.75 | r.25 E5き.25 E5み.5 D5の.5 C5よ.5 D5こ.5 C5が.5 B4お.5 A4に.5",
                    "A4き.5 C5み.25 C5が.25 D5み.5 E5つ.5 G5け.5 E5て.5 | ~.5 r.5 G4せ.25 G4ん.25 C5の.5 C5く.5 D5せ.5 E5ま.25 G5で.75 | r.25 E5み.25 E5ら.5 D5れ.5 C5て.5 D5い.5 C5る.5 r.5 A4に.5").replace("G5み.5 | G5ぎ.5 E5の.5 r.25 E5ほ.25 E5く.5 G5ろ.5 E5を.5", "G5な.5 | G5み.5 E5だ.5 E5の.5 E5あ.5 G5と.5 E5を.5").replace("F5つ.5 D5い.5 A5て1.5", "F5こ.5 D5え.5 A5て1.5")
SING = {
    "点描": " | ".join(["r4"] * 8),
    "三百年前の青": "r.5 E4さ.25 E4ん.25 A4びゃ.5 A4く.25 A4ね.25 G4ん.5 E4ま.5 A4え.5 G4の.5 | r.5 F4あ.5 F4お.5 A4を.5 D5ね.5 C5る1 r.5 | r.5 E4し.5 E4ん.25 A4だ.5 B4ひ.25 C5と.5 B4の.5 r.5 A4て.5 | Bb4つ.5 Bb4き.5 A4を.5 r.5 G4ま.5 Bb4ね.5 C5る1 | "
              "r.5 A4ひ.5 C5び.25 C5の.5 C5い.25 E5れ.5 D5か.5 C5た.5 r.5 | B4ほ.5 B4こ.5 D5り.25 D5の.5 r.25 F5に.5 E5お.5 D5い1 | r.5 E5に.25 E5せ.25 D5も.5 C5の.5 B4と.5 r.25 A4だ.25 C5れ.5 B4も.5 | G#4き.5 B4づ.5 D5か.5 D5な.5 B4い1.5 r.5",
    "だれの筆でも": "r.5 D5だ.5 D5れ.5 E5の.5 F5ふ1 E5で.5 D5で.5 | E5も1.5 r.5 B4か.5 D5け.5 E5る.5 G5の.5 | F5に2 r1 C5き.5 E5み.5 | D5の1.5 r.5 D5か.5 E5お.5 G5だ.5 E5け.5 | r1 D5わ.5 D5た.5 F5し1 D5の1 | A5せ1.5 G5ん.5 F5に1 r.5 E5な.5 | E5る3 r1 | r3.5 A4に.5",
    "にせもの": CHO1, "額縁": " | ".join(["r4"] * 4),
    "しずかな目": "r.5 E4み.25 E4わ.25 A4け.5 A4る.5 A4こ.25 G4と.25 E4が.5 A4き.5 G4み.5 | A4の.5 r.25 F4し.25 A4ご.5 D5と1 r.5 C5う.5 C5そ.5 | B4を.5 r.25 A4お.25 B4と.5 C5す.5 r.25 B4し.25 C5ず.5 B4か.5 A4な.5 | Bb4め1.5 r.5 E4さ.25 G4ん.25 Bb4びゃ.5 Bb4く.25 C5ね.25 C5ん.5 | "
             "C5ま.5 C5え.5 A4の.5 r.5 C5え.5 E5の.5 D5ま.5 C5え.5 | B4で1 r.5 B4き.5 D5み.5 D5の.5 F5ゆ.5 E5び.5 | C5が.5 r.5 E5ふ.5 E5い.5 C5に.5 r.25 A4と.25 C5ま.5 B4る.5 | ~1.5 r2.5",
    "ここにいる": "r.5 D5ど.5 D5お.5 E5し.5 F5て1 E5わ.5 D5た.5 | E5し.5 G5が1 r.5 B4こ.5 D5こ.5 E5に.5 G5い.5 | F5る.5 E5の1.5 r.5 C5え.5 C5の.5 E5な.5 | D5か.5 D5で.5 r.5 D5わ.5 E5ら.5 G5う.5 E5の.5 D5も.5 | r.5 D5え.5 D5の.5 F5ま.5 F5え.5 D5で1 r.5 | A5な.5 G5く.5 F5の.5 D5も.5 r.5 F5き.5 A5み1 | ~2.5 r1.5 | r3.5 A4に.5",
    "ばれてもいい": CHO2,
    "ばらばら": "r1 A4み.25 C5ぎ.25 E5の.5 C5め1 r1 | r.5 D5ひ.25 F5だ.25 D5り.25 C5の.25 A4み.5 D5み1 r1 | r.75 Bb4あ.25 D5さ.25 D5の.25 F5こ.5 D5え1 r1 | r.25 E5よ.25 E5る.25 D5の.25 Bb4せ.5 C5な.5 G5か1 r1 | r.5 C5ば.25 C5ら.25 C5ば.25 C5ら.25 E5に.5 r.25 E5ほ.25 F5ど.5 E5い.25 C5て.75 | r.5 D5な.25 D5ら.25 F5べ.5 F5て.5 A5も1 r1 | r.5 B4き.5 D5み.5 D5わ.5 r.5 E5き.5 E5み.5 D5の.5 | F5ま1 E5ま2 r1",
    "一本の線": "r.5 E4しょ.5 A4め.5 A4い.5 B4の.5 C5と.5 B4こ.5 A4ろ.5 | A4に1.5 r1 C5は.5 C5じ.5 D5め.5 | E5て1 r.5 E5わ.5 D5た.5 C5し.5 D5の.5 E5な.5 | B4を.5 r.5 B4か.5 D5い.5 B4た1.5 r.5 | r.5 A4て.5 D5が.5 r.25 D5ふ.25 F5る.5 E5え.5 D5て1 | r.5 C5ゆ.25 C5が.25 E5ん.5 C5だ.5 r.25 B4な.25 C5ま.5 A4え1 | r.5 B4そ.5 D5れ.5 F5が.5 D5い.5 D5ち.25 B4ば.25 D5ん1 | r.5 B4わ.5 D5た.5 E5し.5 E5だ1 r.5 A4へ.5",
    "ほんもの": "E5た.5 D5く.5 C#5そ1.25 r.25 A4へ.5 E5た.5 D5く.5 | C#5そ.75 r.25 A4こ.5 C#5れ.25 C#5が.25 D5わ.5 E5た.25 E5し.25 G#5の.5 E5て.5 | ~.5 r.5 G#4は.25 G#4じ.25 C#5め.5 C#5て.5 E5か.5 E5い.25 G#5た.75 | r.25 E5わ.25 E5た.5 D5し.5 C#5だ.5 D5け.5 C#5の.25 B4せ.25 C#5ん.5 A4へ.5 | "
            "F#5た.5 E5く.5 D5そ1.25 r.25 A4へ.5 F#5た.5 E5く.5 | D5そ.75 r.25 C#5わ.5 C#5ら.5 E5わ.5 F#5れ.5 A5て1 | G#5も.5 F#5い.5 E5い.5 r.5 F#5き.5 E5み.5 D5に.5 E5だ.5 | D5け.5 B4わ.5 r.25 B4み.25 D5て.5 F#5ほ.5 E5し.5 D5い.5 B4ど.5 | "
            "E5の.5 D5え.5 C#5も1.25 r.25 A4ど.5 E5の.5 D5え.5 | C#5も.75 r.25 A4き.5 C#5み.25 C#5に.25 D5に.5 E5て.5 E5い.5 G#5た.5 | r.5 E5し.5 E5ら.25 E5な.25 G#5い.5 E5ふ.5 C#5り.5 C#5を.5 r.25 C#5し.25 | D5な.5 D5い.5 B4で1 r.25 B4い.25 B4て1 r.5 | "
            "r.5 C#5に.25 C#5せ.25 E5も.5 F#5の.5 E5だ.5 C#5ら.5 r.25 C#5け.25 E5の.5 | F#5じ.5 D5ん.5 A5せ1 F#5い.5 E5で1 r.5 | r.5 B4す.5 D5き.5 F#5な.5 E5こ.5 D5と.5 B4だ.5 D5け.5 | r.5 A4う.5 C#5そ.5 E5じゃ.5 A5な1 A5い1 | ~2 r2 | r4 | r4 | r4",
    "署名": " | ".join(["r4"] * 6)}
NOTES = k.sung(SING); k.lead(NOTES)
MAJ = AT["ほんもの"]
def key(b): return {9, 11, 1, 2, 4, 6, 8} if b >= MAJ else {9, 11, 0, 2, 4, 5, 7}
_vo = k.voice
def voice_(c, reg="mid", lo=55, hi=74, n=4, root=False, avoid=()):
    """長7の和音では根音を、短9の和音では9度を、上の方で鳴らさない（ほかのパートと、半音でぶつかるから）"""
    r, q, nm, bs = split_(c); return _vo(c, reg, lo, hi, n, root, tuple(avoid) + tuple((r + x) % 12 for x in {"maj7": (11,), "maj9": (11,), "m9": (3,)}.get(nm, ())))
k.voice = voice_
# ============ 道具 ============
RG = np.random.default_rng(69); HOLD = "O_______________"
def H2(b): return HOLD if len(k.cs(b)) == 1 else "O_______O_______"
def dr(st, b, v=1.0, **K): s.dr(st, b, v=v, **K)
def ch(st, b, pat, v, n=4, lo=57, hi=76, gate=.95, **o): k.comp(st, b, pat, v=v, reg=o.pop("reg", "ss"), n=n, lo=lo, hi=hi, gate=gate, **o)
GS = {"F6": "x-x-3-2-3-1", "D/A": "x-0-0-2-3-2", "Dadd9": "x-5-4-2-3-0", "Am9": "x-0-2-0-1-0", "Bbmaj7": "x-1-3-2-3-1", "Gm7": "3-5-3-3-3-3", "C9": "x-3-2-3-3-0", "Fmaj7": "1-x-2-2-1-0", "E7b9": "0-2-0-1-3-1", "Dm9": "x-x-0-2-1-1", "Em7": "0-2-0-0-0-0", "G6": "3-2-0-0-3-0", "E7sus4": "0-2-0-2-0-0", "C": "x-3-2-0-1-0", "G6/B": "x-2-0-0-3-0", "Fmaj7/A": "x-0-3-2-1-0", "E7/G#": "4-x-0-1-0-0", "Bm7b5": "x-2-3-2-3-x",
      "Aadd9": "x-0-2-4-2-0", "F#m7": "2-4-2-2-2-2", "C#m7": "x-4-6-4-5-4", "E/B": "x-2-2-1-0-0", "Bm9": "x-2-4-2-3-2", "Dmaj9/A": "x-0-4-2-2-0", "Dmaj9": "x-5-4-6-5-x", "E9": "0-2-0-1-3-2", "E/G#": "4-x-2-4-5-4"}
for c_ in {c for v in CH.values() for c in v.split()}: assert {(GT.TU[6 - i] + int(f)) % 12 for i, f in enumerate(GS[c_].split("-")) if f != "x"} <= set(pcs(c_)), (c_, GS[c_])
ny, nl, nr, cl, am = (s.gtr(n, 6900 + i) for i, n in enumerate(("ny", "nl", "nr", "cl", "am")))
def fing(g, b, order, v, L=1.4):
    """指弾き: 0＝低い弦、1〜4＝細い弦（なぞるだけにしない順番）、x＝低い弦と細い弦をいっしょに"""
    q = k.cs(b); w = 16 // len(q)
    for i, x in enumerate(order):
        if x == ".": continue
        f = g.fr(GS[q[i // w]]); on = sorted(f, reverse=True); up = on[-4:]; e = (i // w + 1) * w / 4 - i / 4
        for st, a in ([(on[0], 6), (up[-1], 0)] if x == "x" else [(on[0], 5)] if x == "0" else [(up[(int(x) - 1) % len(up)], 0)]): g.note(b * 4 + i / 4 + RG.normal(0, .004), min(L, e), st, f[st], v + a + (4 if i % 4 == 0 else 0) + RG.normal(0, 3))
def strum(g, b, pat, v, sp=.012):
    q = k.cs(b); w = 16 // len(q)
    for i, c in enumerate(q):
        sh = GS[c]; L = sorted(g.fr(sh), reverse=True); p = "." * (i * w) + pat[i * w:(i + 1) * w]; I = [j for j, x in enumerate(p) if x != "."]
        for n, j in enumerate(I):
            x = p[j]; nx = I[n + 1] if n + 1 < len(I) else (i + 1) * w; only = L if x == "D" else L[-4:]; g.strum(b * 4 + j / 4, (nx - j) / 4 * .97, sh, "D" if x in "Dd" else "U", v * {"D": 1.06, "d": .85, "u": .74}[x] + RG.normal(0, 2), sp, only=only)
def lick(g, b, t, v=92, lo=1, hi=4, near=5):
    q = b * 4.0
    for w in t.split():
        n, d = w.split(":"); d = float(d); m = n.rstrip("/")
        if m != "r":
            p = n2m(m); st, f = min(((x, p - GT.TU[x]) for x in range(lo, hi + 1) if 0 <= p - GT.TU[x] <= 19), key=lambda y: abs(y[1] - near)); near = .6 * near + .4 * f; a = v + (6 if q % 1 < .01 else 0) + RG.normal(0, 3)
            if "/" in n: g.note(q, .08, st, max(0, f - 2), v - 16); g.note(q + .08, d * .98 - .08, st, f, a)
            else: g.note(q + RG.normal(0, .004), d * .98, st, f, a)
        q += d
def bl(st, b, pat, v, lo=28, gate=.94): k.bl(st, b, pat, v, gate=gate, lo=lo)
Q7 = lambda c: {"C9": "C7", "E7b9": "E7", "E7/G#": "E7", "F6": "F", "D/A": "D", "Dadd9": "D", "G6": "G", "G6/B": "G", "Fmaj7/A": "Fmaj7", "E7sus4": "E7", "Aadd9": "A", "E/B": "E", "E/G#": "E", "Dmaj9/A": "Dmaj7", "E9": "E7"}.get(c, c.replace("maj9", "maj7").replace("m9", "m7"))
def me(st, b, src, v, lo=57, hi=81, bars=1, half=False): s.s1(st, b, src, [" ".join(Q7(x) for x in k.cs(b + e)) for e in range(bars)], key(b), "R", v, 0, lo, hi, half=half)
def hop(b, pat, v, lo=62, hi=78):
    """跳ぶシンセ: 声部の番号（0〜2）、^ 1オクターブ上、+ 2音の和音"""
    o = []
    for j, t in enumerate(pat.split()):
        if t == ".": o.append("."); continue
        T = sorted(k.voice(k.at(b * 4 + j * .25 + 1e-6), "hop", lo, hi, 3)); p = T[int(t[0]) % 3] + (12 if "^" in t else 0); o.append(songvoc.nm(p) + ("," + songvoc.nm(T[(int(t[0]) + 1) % 3] + (12 if "^" in t else 0)) if "+" in t else ""))
    s.six("oj", b, " ".join(o), v=v, d=.2, hi=hi - 2)
HP = ("0 0^ . 0 1 . 1^ . 2 . 2^ 2 . 1^ 1 .", "0 . 0^ 0 . 1 1^ . 2+ . 2^+ . 2+ . 0^ 0")
# ---- 点描: 旋律を、6つの楽器に、1音ずつばらまく ----
DOT = ("d1", "d2", "d5", "d3", "d4", "d2")
def dots(b0, bars, melody, p0, p1, v=88, tr=0, order=0):
    """melody＝[(拍, 長さ, 高さ, _)]（サビの節）。p0 → p1 と、点の数がふえる。強い拍の点は、早くからある"""
    R = s.R("dots", b0, order); a = melody[0][0] // 4 * 4 if melody else 0
    for j, (q, d, p, w) in enumerate(melody):
        u = (q - a) / (bars * 4); pr = p0 + (p1 - p0) * u + (.3 if q % 1 < .01 else 0)
        if R.random() < pr: s.add(DOT[(j * 5 + order) % 6], b0 * 4 + q - a, .3, p + tr + (12 if (j * 7 + order) % 5 == 0 else 0), v + (6 if q % 1 < .01 else -4) + R.normal(0, 4))
HOOK = [e for e in NOTES if AT["にせもの"] * 4 - .01 <= e[0] < (AT["にせもの"] + 8) * 4]
# ============ 1. 点描 ============
B = AT["点描"]; dots(B, 8, HOOK, .12, 1.05)
for i in range(8):
    b = B + i; ch("grn", b, H2(b), 44 + i * 3, 3, 60, 77); i >= 4 and s.add("sub", b * 4, 3.8, k.rt(k.ch(b), 26), 58 + i * 4); i >= 4 and dr("pc", b, SS="...x..x....x..x.", v=.5 + (i - 4) * .08); i >= 6 and dr("pc", b, K="o...o...o...o...", v=.6)
s.dr("kt", B + 7, S="............o.oo", v=.7); k.quiet((B + 8) * 4 - .75, (B + 8) * 4, keep=("d1", "d2", "d3", "d4", "d5"))
# ---- 3・3・2 の足もと ----
KD, SD = ("O...O...O...O...", "O...O...O...O..."), ("...o..o....o..o.", "...o..o....o..oo"); BD = ("r--r--R-r--r--5-", "r--r--R-r--r-ri-")
def groove(b, i, v=1.0, lv=0, bass=96):
    """3・3・2。2小節で1まわり"""
    dr("kt" if lv else "pc", b, K=KD[i % 2] if lv else ("o.....o.o.......", "o.....o.o...o...")[i % 2], v=v); dr("pc", b, SS="...x..x....x..x." if i % 2 == 0 else "...x..x....x.xx.", H=("x.x.x.x.x.x.x.x.", "x.x.x.xxx.x.x.x.")[i % 2] if lv < 2 else "................", v=.82 * v); lv and dr("kt", b, S=SD[i % 2], v=.62 * v)
    bl("bs" if lv else "b2", b, BD[i % 2], bass); s.add("sub", b * 4, 1.4, k.rt(k.ch(b), 26), 84); s.add("sub", b * 4 + 1.5, 2.3, k.rt(k.ch(b, 1) if len(k.cs(b)) > 1 else k.ch(b), 26), 80) if len(k.cs(b)) == 1 else s.add("sub", b * 4 + 2, 1.8, k.rt(k.ch(b, 1), 26), 82)
FA = ("0.3.2.4.0.3.2.3.", "0..3.24.0..4.23.", "x.32.4.3x.24.3.2"); NS = ("D..d..d.D..d..du", "D..d..d.D..d.dud")
# ============ 2. 三百年前の青 ============
B = AT["三百年前の青"]
for i in range(8):
    b = B + i; last = i == 7; fing(ny, b, FA[i % 2] if not last else "x.32.4.3........", 82 + i)
    if i >= 2: groove(b, i, .8 + i * .015, 0, 86 + i) if not last else (dr("pc", b, K="o.....o.........", SS="...x..x.........", v=.8), bl("b2", b, "r--r--R---------", 90))
    else: bl("b2", b, "r-------r-----5-", 82); s.add("sub", b * 4, 3.8, k.rt(k.ch(b), 26), 72)
    i >= 4 and ch("pad", b, H2(b), 46 + i * 2, 3, 55, 72)
dots(B, 8, [(q, d, p, w) for q, d, p, w in HOOK], .10, .18, 66, 0, 2)
# ============ 3・7. サビ前 ============
def pre(B, two=False):
    for i in range(8):
        b = B + i; w = i * 2 + (6 if two else 0)
        if i < 6:
            ch("pno", b, ("O_____O_____O___", "O_____O_____O_O_")[i % 2], 72 + w, 4, 57, 76, .92); s.add("pno", b * 4, 3.7, k.rt(k.ch(b), 28), 76 + w); bl("b2" if not two else "bs", b, "r-----r-----r---" if i < 4 else "r--r--r-r--r--r-", 90 + w); s.add("sub", b * 4, 3.8, k.rt(k.ch(b), 26), 78); ch("pad", b, HOLD, 52 + w, 3, 55, 72); ch("cho", b, HOLD, 46 + w * 1.4, 3, 57, 74)
            strum(ny, b, "D.....d.....d..." if i < 4 else "D..d..d.D..d..d.", 84 + w); dr("pc", b, K="o...............", SS="........x.......", H="x...x...x...x..." if i < 4 else "x.x.x.x.x.x.x.x.", v=.8 + i * .02); two and dr("kt", b, K="O.......O.......", v=.7)
            if i >= 4: dr("kt", b, S=("....o.......o...", "o...o...o.o.oooo")[i - 4], v=.55 + (i - 4) * .15)
        elif i == 6: [ch(st, b, "O___________....", v, n) for st, v, n in (("pno", 92, 4), ("cho", 76, 3), ("pad", 66, 3))]; strum(ny, b, "D...............", 100); bl("bs", b, "r-----------....", 104); s.add("sub", b * 4, 2.8, 28, 90); [s.hit("kt", b * 4, x, v) for x, v in (("K", 116), ("S", 106), ("C1", 100))]
        else: lick(nl, b, "r:1 E4:.25 F4:.25 G#4:.25 B4:.25 D5:.5 F5:.5 E5:.5", 88)      # サビの前は、ギター1本だけ
pre(AT["だれの筆でも"])
# ============ 4・8. にせもの ============
PP = ("O..O..O.O..O..O.", "O..O..O.O..O.OO."); PH = "O_____O_O_____O_"
def chorus(b0, n, lv=0, src=(), crash=(0, 8), end=(3, 7, 11), kit="kt"):
    for i in range(n):
        b = b0 + i; j = i % 2; v = lv * 3; e = i in end; mid = 4 <= i % 16 < 8
        groove(b, i, 1.0, 1 if not mid else 2, 100 + v); mid and dr("pc", b, RD="x.x.x.x.x.x.x.x.", v=.7); dr("kt", b, S="....O.......O...", v=.9)
        if lv: dr("dr", b, K=("o.....o.o.......", "o.....o.o...o...")[j], S="....o.......o..." if not e else "....o.....o.oooo", H="x.x.x.x.x.x.x.x." if not mid else "................", RD="x...x...x...x..." if mid else "................", v=.82 + lv * .05)
        strum(ny, b, NS[j] if not e else "D..d..d.D.......", 94 + v); fing(nl, b, FA[2] if not mid else FA[0], 78 + v)
        ch("pno", b, PP[j] if not mid else PH, 86 + v, 4, 57, 76, .85); s.add("pno", b * 4, 1.4, k.rt(k.ch(b), 28), 90 + v); s.add("pno", b * 4 + 1.5, 2.3, k.rt(k.ch(b), 28) + 12, 82 + v)
        ch("ss", b, PP[j].replace("..", "__").replace("O.", "O_") if not mid else HOLD, 80 + v, 4); ch("cho", b, HOLD, 60 + v * 2, 4); ch("og", b, HOLD, 60 + v, 3, 55, 72); lv and ch("pop", b, PP[j], 84 + v, 4, gate=.5)
        if lv and not e: hop(b, HP[j], 78 + v)
        j == 0 and s.mel("bell", b, "%s:4" % songvoc.nm(max(k.voice(k.ch(b), "bell", 82, 94, 2))), v=70, metric=False)
    for i, x in enumerate(src): x and me("fe", b0 + i, x, .8, 60, 82)
    for i in crash: s.hit("kt", (b0 + i) * 4, "C1" if i % 8 == 0 else "C2", 102 + lv * 4)
B = AT["にせもの"]; chorus(B, 15, 0, (13, 14, 15, 0, 16, 17, 18, 0, 19, 20, 13, 0, 14, 15, 16)); b = B + 15; groove(b, 1, .9, 1, 98); strum(ny, b, "D..d..d.D.......", 92); ch("pno", b, "O_______________", 84); s.add("pno", b * 4, 3.6, k.rt(k.ch(b), 28), 88); ch("cho", b, HOLD, 60, 4); lick(nl, b, "r:1.5 E5/:.5 D5:.5 C5:.5 B4:.5 A4:.5", 96)
for i, t in ((3, "r:3 B4:.25 C5:.25 D5:.25 E5:.25"), (7, "r:2.5 F5/:.5 E5:.5 D5:.5"), (11, "r:2 E5/:.5 D5:.5 B4:.5 G#4:.5")): lick(nr, B + i, t, 96)
# ============ 5. 額縁（ナイロンギターが、節を弾く） ============
B = AT["額縁"]
for i, t in enumerate(("E5/:.5 D5:.5 C5:1 r:.5 A4:.5 E5:.5 D5:.5", "C5:.75 r:.25 A4:.5 C5:.25 C5:.25 D5:.5 E5:.5 G5/:.5 E5:.5", "F5/:.5 E5:.5 D5:1 r:.5 A4:.5 D5:.5 F5:.5", "E5:.5 D5:.5 B4:.5 G#4:.5 F5/:.5 E5:.5 D5:.5 B4:.5")): b = B + i; lick(nr, b, t, 104); groove(b, i, .92, 1, 96); strum(ny, b, NS[i % 2] if i < 3 else "D..d..d.D.......", 86); ch("pad", b, HOLD, 60, 3, 55, 72); ch("pno", b, "O..O..O.........", 74, 3, 57, 74, .7)
s.dr("kt", B + 3, T3="............o...", T4="..............oo", v=.8); s.hit("kt", B * 4, "C2", 96)
# ============ 6. しずかな目（印象派: 輪かくが、にじむ） ============
B = AT["しずかな目"]
for i in range(8):
    b = B + i; last = i == 7; ch("pad", b, H2(b), 60 + i, 3, 55, 72); ch("grn", b, H2(b), 62, 3, 60, 77); brk = ("0.2.1.3.2.0.3.1.", "0.3.1.2.0.2.3.1.")[i % 2]; V = [sorted(k.voice(k.at(b * 4 + x / 4 + 1e-6), "imp", 64, 83, 4)) for x in range(16)]; [s.add("fe", b * 4 + x / 4 + RG.normal(0, .01), min(2.6, (4 if len(k.cs(b)) == 1 or x >= 8 else 2) - x / 4), V[x][int(c_) % 4], 60 + i + (5 if x % 4 == 0 else 0) + RG.normal(0, 4)) for x, c_ in enumerate(brk) if c_ != "."]
    lick(am, b, ("E5:4", "D5:4", "C5:4", "Bb4:2 G4:2", "A4:4", "B4:4", "C5:2 E5:2", "D5:2 B4:2")[i], 88, near=8)
    if not last: dr("pc", b, K=("o.....o.o.......", "o.....o.o.....o.")[i % 2], SS="...x..x....x..x.", H="x.x.x.x.x.x.x.x." if i >= 4 else "................", v=.72 + i * .02); bl("b2", b, ("r-----r-r-----5-", "r-----r-r---r-i-")[i % 2], 88 + i); s.add("sub", b * 4, 3.8, k.rt(k.ch(b), 26), 78)
    else: bl("b2", b, "r---------------", 88); s.add("sub", b * 4, 3.6, 28, 78); lick(nl, b, "r:2 F5:.5 E5:.5 D5:.5 B4:.5", 82)
pre(AT["ここにいる"], True)
# ============ 8. ばれてもいい ============
B = AT["ばれてもいい"]; chorus(B, 15, 1, (18, 13, 20, 0, 15, 16, 14, 0, 17, 19, 18, 0, 13, 15, 14), crash=(0, 4, 8, 12)); b = B + 15; groove(b, 1, .95, 1, 102); strum(ny, b, "D..d..d.D..d.dud", 96); ch("pno", b, "O..O..O.O_______", 90); s.add("pno", b * 4, 3.6, k.rt(k.ch(b), 28), 92); ch("cho", b, HOLD, 68, 4); hop(b, HP[1], 84)
for i, t in ((3, "r:2.5 D5/:.5 E5:.5 G5:.5"), (7, "r:2 B4:.25 D5:.25 F5:.5 G#5/:.5 F5:.5"), (11, "r:2 B4:.5 D5:.5 E5/:.5 G#5:.5"), (15, "r:1.5 C5:.5 E5:.5 A5/:1.5")): lick(nr, B + i, t, 100)
# ============ 9. ばらばら（キュビズム: 1小節の16分を、3・5・4・4 に切って、ならべかえる。上と下で、ちがう切り方） ============
B = AT["ばらばら"]; CUT = ((0, 3, 8, 12), (0, 5, 8, 11), (0, 4, 7, 12), (0, 3, 7, 12))
for i in range(8):
    b = B + i; C = CUT[i % 4]; c = k.ch(b); T = sorted(k.voice(c, "cub", 57, 76, 4)); R = s.R("cub", b); last = i >= 6
    for n, x in enumerate(C):
        st = ("pno", "nl", "ss", "pop")[(n + i) % 4]; L = (C + (16,))[n + 1] - x
        if st == "nl": nl.strum(b * 4 + x / 4, L / 4 * .6, GS[c], "D", 92, .008)
        else: [s.add(st, b * 4 + x / 4, L / 4 * (.45 if n % 2 else .9), p + (0, 12, 0, -12)[n] * (st == "pno"), 88 + R.normal(0, 3)) for p in T]
        s.hit("kt", b * 4 + x / 4, ("K", "S", "K", "T3")[(n + i) % 4], 98); s.add("bs", b * 4 + x / 4, min(.9, L / 4 * .8), k.rt(c, 28) + (0, 12, 0, 7 if (k.rt(c, 28) + 7) % 12 in pcs(c) else 12)[n], 104)
    s.add("sub", b * 4, 1.8, k.rt(c, 26), 86); [s.add(DOT[(j + i) % 6], b * 4 + q / 4, .3, T[(j * 3 + i) % len(T)] + 12, 84 + R.normal(0, 4)) for j, q in enumerate((2, 5, 6, 10, 13, 15)[: 3 + i % 4])]; dr("pc", b, H=("x..x.x..x.xx..x.", "xx..x.x..x..x.x.", "x.x..xx.x...x.xx", "x...x.xx.x.x..x.")[i % 4], v=.8)
    i >= 4 and ch("cho", b, HOLD, 52 + i * 3, 3, 57, 74)
b = B + 7; k.quiet(b * 4 + 3.0, b * 4 + 4, keep=())
# ============ 10. 一本の線（ギター1本と、声） ============
B = AT["一本の線"]
for i, t in enumerate(("A2:1 E3:.5 A3:.5 C4:1 E3:1", "F2:1 C3:.5 A3:.5 C4:.5 E4:.5 A3:1", "C3:1 G3:.5 C4:.5 E4:1 G3:1", "E2:1 B2:.5 G3:.5 B3:1 D4:1", "D3:1 A3:.5 C4:.5 F4:1 A3:1", "A2:1 E3:.5 C4:.5 B3:.5 C4:.5 E4:1", "B2:1 F3:.5 A3:.5 D4:1 F4:1", "E2:1 B2:.5 A3:.5 B3:.5 D4:.5 E4:1")): lick(ny, B + i, t, 80 + i, lo=1, hi=6, near=3)      # 1音ずつの、1本の線
for i in (4, 5, 6, 7): b = B + i; ch("pad", b, HOLD, 40 + i * 4, 3, 55, 72); ch("cho", b, HOLD, 36 + i * 5, 3, 57, 74)
s.dr("kt", B + 7, S="....o...o...o.oo", T3="........o.o.....", T4="............oo..", v=.9); s.dr("dr", B + 7, S="........o.o.oooo", v=.7); s.add("sub", (B + 7) * 4, 3.3, 28, 78)
# ============ 11. ほんもの（同じ節・同じ形の、イ長調） ============
B = AT["ほんもの"]; chorus(B, 16, 2, (13, 14, 15, 0, 16, 17, 18, 0, 19, 20, 13, 0, 14, 15, 18, 0), crash=(0, 4, 8, 12), end=(3, 7, 11, 14)); b = B + 15; k.quiet(b * 4 - .25, b * 4 + 2.0, keep=())      # 「うそじゃ」は、声だけ。「ない」で、全員が帰ってくる
[ch(st, b, "........O_______", v, n) for st, v, n in (("cho", 74, 4), ("og", 70, 3), ("ss", 90, 4), ("pno", 98, 4))]; strum(ny, b, "........D..d..du", 100); s.add("sub", b * 4 + 2, 1.9, k.rt(k.ch(b), 26), 88); [s.hit("kt", b * 4 + 2, x, v) for x, v in (("K", 118), ("S", 108), ("C1", 112))]
for i, t in ((3, "r:3 B4:.25 C#5:.25 D5:.25 E5:.25"), (7, "r:2.5 F#5/:.5 E5:.5 D5:.5"), (11, "r:3 G#5/:.5 B5:.5")): lick(nr, B + i, t, 102)
dots(B, 8, [(q - (AT["にせもの"] - B) * 4, d, p, w) for q, d, p, w in [e for e in NOTES if B * 4 - .01 <= e[0] < (B + 8) * 4]] and [e for e in NOTES if B * 4 - .01 <= e[0] < (B + 8) * 4], .5, .8, 78, 12, 3)
for i, t in enumerate(("r:2 E5/:.5 D5:.5 C#5:1", "r:.5 A4:.5 E5:.5 D5:.5 C#5:.75 r:.25 A4:.5 E5:.5", "F#5/:.5 E5:.5 D5:1.5 r:.5 A4:.5 F#5:.5", "E5:.5 D5:.5 B4:.5 D5:.5 E5/:1 G#5:1")): lick(nr, B + 16 + i, t, 106)
for i in range(16, 20): b = B + i; j = i % 2; groove(b, i, 1.0, 1, 106); dr("kt", b, S="....O.......O..." if i < 19 else "....O...O.O.OOOO", v=.92); dr("dr", b, K=("o.....o.o.......", "o.....o.o...o...")[j], S="....o.......o...", RD="x.x.x.x.x.x.x.x.", v=.9); strum(ny, b, NS[j], 98); ch("pno", b, PP[j], 92, 4, 57, 76, .85); s.add("pno", b * 4, 1.4, k.rt(k.ch(b), 28), 94); ch("ss", b, HOLD, 88, 4); ch("cho", b, HOLD, 70, 4); ch("pop", b, PP[j], 88, 4, gate=.5); hop(b, HP[j], 86)
s.hit("kt", (B + 16) * 4, "C1", 110)
# ============ 12. 署名（点が、1つの和音に集まる） ============
B = AT["署名"]
for i in range(5): b = B + i; fin = i == 4; fing(ny, b, FA[i % 2] if not fin else "................", 80 - i * 2); not fin and bl("b2", b, "r-----r-r-----5-", 88 - i * 3); ch("pad", b, HOLD, 56 - i * 3, 3, 55, 72); i < 3 and dr("pc", b, K="o.....o.o.......", SS="...x..x....x..x.", v=.74 - i * .06); s.add("sub", b * 4, 3.8, k.rt(k.ch(b), 26), 76 - i * 3)
for i, t in enumerate(("r:1 E5:.5 D5:.5 C#5:2", "r:2 A4:.5 E5:.5 D5:.5 C#5:.5", "r:1 F#5/:.5 E5:.5 D5:2", "B4:1 D5:1 G#4:2")): lick(nr, B + i, t, 90 - i * 3)
q = (B + 4) * 4; ny.strum(q, 7.4, GS["Aadd9"], "D", 82, .05); [s.add(st, q + j * .25 * (1 if j < 5 else 0), .5, n2m(p), 86 - j * 3) for j, (st, p) in enumerate((("d1", "A4"), ("d2", "C#5"), ("d5", "E5"), ("d3", "B5"), ("d4", "C#6")))]; [s.add(st, q + 2.0, .8, n2m(p), 78) for st, p in (("d1", "A4"), ("d2", "C#5"), ("d5", "E5"), ("d3", "B5"), ("d4", "E6"))]; s.add("fe", q, 7.0, n2m("A2"), 66)
# ============ 調声 ============
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); K = KIND.get(n, "verse"); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]; mk = ""
    if K == "chorus" or (K == "pre" and q >= 16):
        if L >= .75 or x["head"]: mk += "!"
        if up and x["midi"] >= x["prev"] + 5 and L >= .5: mk += "/"
        return mk + ("~" if L >= 1.4 else "")
    if n == "一本の線": return "!" if x["bar"] == AT["一本の線"] + 7 and x["pos"] >= 3.4 else ("?" if L <= .5 and not x["head"] else "") + ("/" if up and x["midi"] >= x["prev"] + 3 and L >= .9 else "") + ("~" if L >= 1.4 else "")
    return ("!" if x["head"] else "?" if L <= .25 else "") + ("/" if up and x["midi"] >= x["prev"] + 4 and L >= .5 else "") + ("~" if L >= 1.4 else "")
VX = k.vox(); VX.N["voc"] = NOTES; PCS = lambda b, d=0: [x for x in pcs(k.at(b)) if not (k.at(b).split("/")[0].endswith(("9", "maj7")) and x == split_(k.at(b))[0] and d >= 1)] or pcs(k.at(b)); UPT = ((3, 0), (4, 0), (5, .8), (7, 2), (8, 1.2), (9, 1.2))
CHO3 = ("にせもの", "ばれてもいい", "ほんもの"); CN = [e for e in NOTES if k.where(e[0] + .6)[0] in CHO3]; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN
VX.N["voc2"] = sorted(sum((VX.under(NOTES, PCS, AT[n] * 4 - .6, FIN(n)) for n in CHO3), []) + VX.under(NOTES, PCS, (AT["だれの筆でも"] + 4) * 4, FIN("だれの筆でも") - 1) + VX.under(NOTES, PCS, (AT["ここにいる"] + 4) * 4, FIN("ここにいる") - 1))
VX.N["voc3"] = sorted(VX.under(NOTES, PCS, (AT["ばれてもいい"] + 8) * 4 - .6, FIN("ばれてもいい"), up=True, table=UPT) + VX.under(NOTES, PCS, AT["ほんもの"] * 4 - .6, FIN("ほんもの"), up=True, table=UPT))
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
ALONE = lambda N: [e for e in N if not (MAJ + 15) * 4 - .01 <= e[0] < (MAJ + 15) * 4 + 1.99]      # 最後の「うそじゃ」は、ひとりの声で
CN = ALONE(CN); VX.N["dbl1"] = CN; VX.N["dbl2"] = CN; VX.N["voc2"], VX.N["voc3"] = ALONE(VX.N["voc2"]), ALONE(VX.N["voc3"])
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({"三百年前の青": (-.18, -.04), "だれの筆でも": (-.06, .14), "にせもの": (.12, .22), "しずかな目": (-.2, -.06), "ここにいる": (0, .18), "ばれてもいい": (.18, .28), "ばらばら": (.02, .16), "一本の線": (-.34, -.1), "ほんもの": (.24, .36)})
    if W("voc"): VX.sing("voc", NOTES, "whisper", tune, {"verse": 8, "pre": 11, "chorus": 14, "bridge": 11, "outro": 12}, DY, more=dict(human=.2, hCons=2.0))
    if W("dbl1"): VX.sing("dbl1", CN, "whisper", tune, {"chorus": 9}, [], human=.42, more=SV_(.2, .985))
    if W("dbl2"): VX.sing("dbl2", CN, "whisper", tune, {"chorus": 9}, [], human=.42, more=SV_(.2, 1.02))
    if W("voc2"): VX.sing("voc2", VX.N["voc2"], "whisper", lambda x: "", {"chorus": 8}, [], human=.3, more=SV_(.45, .97))
    if W("voc3"): VX.sing("voc3", VX.N["voc3"], "whisper", lambda x: "", {"chorus": 8}, [], human=.35, more=SV_(.5, 1.05))
k.melodize(NOTES)
# ============ 混ぜる ============
LOUD = {"点描": -17, "三百年前の青": -15.2, "だれの筆でも": -14.6, "にせもの": -11.9, "額縁": -13.2, "しずかな目": -15, "ここにいる": -14, "ばれてもいい": -11.5, "ばらばら": -13, "一本の線": -18, "ほんもの": -11.1, "署名": -16}
KTGT = [-3.5, 0, -2, -2.8, -3.2, -4.6, -6.6, -9.8, -14.5]; TOP = 0.0; MONO = 130; KICKS = ("kt",); BASSES = ("bs", "b2", "sub"); LEADS = {"*": ["nr"], "点描": ["d1"]}; SKIP = ("mel", "d1", "d2", "d3", "d4", "d5", "bell", "grn"); FADE = 2.8; RAMP = .02; LUFS = -12.6; DESC = "仮（重音テトの、ナイロンギターのダンスポップ。にせものの絵の画家）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}; DT = lambda p: d(lv=-24, eq=[H(300), ("hs", 9000, -1.5)], w=.4, pan=p, pl=-16, hl=-20, au={"点描": 5, "ばらばら": 2, "署名": 4})
    return {"kt": d(lv=-16.6, tr=(3, -1), peak=16, rm=-26, pl=-30), "dr": d(lv=-21, tr=(2, 0), rm=-22, pl=-26), "pc": d(lv=-21.5, tr=(3, -1), rm=-26, pl=-26, w=1.1, au={"三百年前の青": 1.5, "しずかな目": 1.5, "点描": 1, "署名": 1}), "sub": d(lv=-20.5, eq=[H(25), ("lpf", 900)], duck=2), "bs": d(lv=-19.5, eq=[H(55), ("pk", 260, -1.5, 1)], w=.6, lo=150, duck=2), "b2": d(lv=-19, eq=[H(40), ("pk", 230, -1.5, 1), ("pk", 850, 2, .8)], comp=(3, 2.2, 16, 140), peak=14, duck=1.5, rm=-26),
        "ny": d(lv=-20, eq=[H(90), ("pk", 240, -2, 1), ("hs", 8000, -1)], w=.7, pan=-.35, rm=-22, pl=-22, hl=-26, au={"一本の線": 2, "にせもの": -1.5, "ばれてもいい": -1.5, "ほんもの": -1.5, "署名": 1}, **vk(2400, 3)), "nl": d(lv=-23.5, eq=[H(130), ("pk", 260, -2, 1)], w=.6, pan=.55, rm=-22, pl=-21, hl=-25, au={"だれの筆でも": 4, "ここにいる": 4, "ばらばら": 2, "しずかな目": 2}, **vk(2500, 3)), "nr": d(lv=-19, eq=[H(130), ("pk", 260, -1.5, 1), ("pk", 3000, 1, 1)], w=.8, pan=.2, rm=-22, pl=-18, hl=-21),
        "pno": d(lv=-22.5, eq=[H(55), ("pk", 300, -2, 1), ("pk", 3200, 1, 1)], comp=(4, 2, 14, 140), w=.95, duck=1.2, rm=-24, pl=-23, hl=-26, au={"ばらばら": 1.5}, **vk(2100, 3)), "fe": d(lv=-25, eq=[H(180), ("pk", 330, -2, 1), ("hs", 5000, 2)], w=1.1, pan=.15, rm=-23, pl=-18, hl=-19, duck=1, au={"しずかな目": 3, "署名": 2}, **vk(2300, 3)), "pad": d(lv=-27.5, eq=[H(160)], w=1.25, hl=-17, duck=1.5, au={"しずかな目": 2}, **vk(1800, 2)), "cho": d(lv=-27.5, eq=[H(220), ("pk", 2500, -2, .8)], w=1.2, duck=2, hl=-18, **vk(2000, 3)), "og": d(lv=-28, eq=[H(170), ("pk", 340, -2, 1)], w=1.2, hl=-22, duck=1.5, **vk(1800, 3)),
        "am": d(lv=-23, eq=[H(200)], w=1.2, pl=-15, hl=-14, **vk(2300, 2)), "grn": d(lv=-29, eq=[H(400)], w=1.3, hl=-14, au={"点描": 2}), "ss": d(lv=-25, eq=[H(200), ("pk", 400, -2, 1), ("hs", 7500, -3)], w=1.15, duck=2.5, pl=-22, hl=-26, **vk(2300, 4)), "pop": d(lv=-26.5, eq=[H(210), ("hs", 7500, -2)], w=1.1, duck=2, pl=-20, hl=-25, au={"ばらばら": 3}, **vk(2500, 3)), "oj": d(lv=-24.5, eq=[H(260), ("pk", 3300, -1.5, 1), ("hs", 8500, -2)], w=1.0, pan=-.3, duck=2, pl=-19, hl=-24, **vk(2600, 3)),
        "d1": DT(-.7), "d2": DT(.75), "d3": DT(-.25), "d4": DT(.4), "d5": DT(.05), "bell": d(lv=-29, eq=[H(400)], pl=-15, hl=-16), "_verbduck": dict(pl=2, hl=2, rm=.5)} | ({} if vocal else {"mel": d(lv=-18)})
VOX = dict(vx=VX, main="voc", duo=[("dbl1", -10, -.85, .2), ("dbl2", -10, .85, .2)], hold=2.0, bright=0, air=-16.5, back=[("voc2", 7.5, .75), ("voc3", 9, .85)], target={"*": 1.5, "三百年前の青": 1.8, "しずかな目": 1.8, "ばらばら": 1.8, "一本の線": 2.4}, plate={"*": -18, "しずかな目": -14, "一本の線": -17}, hall={"*": -25, "しずかな目": -18, "一本の線": -22})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
songrun.main(globals())
