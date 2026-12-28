#!/usr/bin/env python3
# U17-75「伏せ字」（ふせじ・仮）— 重音テト（クリア）の、手紙のロック。148・ニ短調（いちばん低い弦をレまで下げたギター）。
# 2026-12-28 17:29 「良い」と言われた作り方（物語から流れを決める・同時に6つまで・主役と返事と休みを書く・はじめの部分だけ先に聞いてもらう）で、つぎの曲
# 物語: 遠い町から、「あなた」の手紙がとどく。いつも、だれかが先に読んでいて、大事な所が、黒い帯でぬりつぶされている。「わたし」は、黒い四角の中に、いちばんこわい言葉を入れて、ひとりで読んで、ひとりで消す。
#   さいごにとどいた手紙は、はじからはじまで、まっ黒だった。窓にかざすと、光がもれた。黒い紙に、針で、小さな穴があけてあった。天井に、星がならんで「かえるよ」と読めた。
#   帰ってきたあなたに、いちばんはじめの手紙を、声で読んでもらう。「ぼくは へいきです」「ここは 花の さく 町で」「夜は 星が よく ふります」。読みながら、あなたは、一度もわたしの目を見なかった。
#   そうか、星がふったんだね。わたしも、ひとつだけ、だまって黒くぬった。「■■■■」。（うそつき、とも、だいすき、とも読める）
# この曲だけのもの:
#   ① 黒い帯: 手紙の、ぬりつぶされた言葉の所だけ、歌も伴奏も消えて、バンド全員が、その言葉の文字の数だけ打つ。打つ高さは、その言葉の旋律（へいき＝ファミド・はなのさく＝ラソファソミ・ほし＝ソシ♭・たくさん＝ドレファミ・かえり＝ファソラ）
#   ② リフは、ぬりつぶされた言葉だけを、手紙の順にならべたもの（3・休み・5・休み・2・4 で、ちょうど8分16個＝2小節）。だから、リフも、言葉でできている
#   ③ 歌のすき間の返事も、ギターが、ぬりつぶされた言葉の旋律で言う。最後に、同じ高さで、声がその言葉を歌う（後半で書く）
#   ④ 2通めの手紙は、黒い所のほうが多い。黒がふえて、そのままサビになだれこむ
# 太鼓の一部は、本物のドラマーの演奏（Groove MIDI Dataset・CC BY 4.0。145 のロック・140 の半分の速さのロック・144 のパンク）のずれと強さのまま
# 使わないもの: ジャズ・はねるリズム・クラップ・上がっていく効果音・やまびこ・ずっと続くミュートの刻み・上下になぞるだけの分散和音・歌をなぞるリード・オーケストラの楽器・ギターのビブラート
# 使い方: python3 u17_75_fuseji.py sing [voc・dbl1・dbl2・voc2] | render [パート…] | mix 出力.flac | scenes 曲.flac | loo 場面 | clash | json 出力.json
from pk_lib import *
import mido
GT.TU.update({6: 38, 5: 45, 4: 50, 3: 55, 2: 59, 1: 64})      # ドロップD
TITLE = "伏せ字（仮）"; BPM = 148
SC = [("一通め", 12), ("黒い帯", 8), ("だれかが先に", 16), ("こわい言葉", 8), ("二通め", 8), ("すかしても", 16), ("帯がもどる", 4)]
KIND = {"一通め": "verse", "黒い帯": "solo", "だれかが先に": "verse", "こわい言葉": "pre", "二通め": "bridge", "すかしても": "chorus", "帯がもどる": "solo"}
k = Kit(BPM, SC, KIND, "/tmp/song75", seed=75, tail=3.0); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z; k.TU = GT.TU
for n, p in dict(kt="naked", kc=124, bs=32, sub=36, hl="loudL", hr="loudR", wl="wallL", wr="wallR", sm="strumL", rg=42, ld="leadR", mel=88).items(): s.use(n, p)
LET = "Dm9|Am7|Bbmaj7#11|Bbmaj7|Gm9|C6|Gm7/Bb|C6|F6|Am7|Bbmaj7|A7 A7sus4"; RIF = "Dm7|Am7|Dm7|Am7"
k.chords({"一通め": LET, "黒い帯": RIF + "|" + RIF, "だれかが先に": "Dm9|C6|Bbmaj7|Fmaj7|Gm9|Bbmaj7#11|Am7|C6|Bbmaj7|C6|Dm9|Gm9|Gm9|A7sus4 A7|Dm9|Dm9", "こわい言葉": "Bbmaj7|C6|A7sus4|A7|Gm9|Bbmaj7|A7sus4|A7", "二通め": "Dm9|Am7|Bbmaj7#11|Bbmaj7|Gm9|C6|Gm7/Bb|C6",
          "すかしても": "Bbmaj7|C6|Gm9|A7sus4 A7|Dm9|C/E|Bbmaj9|C6|Gm9|C6|Fmaj7|C6|Gm9|A7sus4 A7|Dm9|Dm9", "帯がもどる": RIF})
# ============ 歌 ============
R8 = lambda n: " | ".join(["r4"] * n)
SING = {
    "一通め": "r.5 D5げ.5 D5ん.5 F5き.5 E5に1 C5し.5 D5て.5 | A4い.5 C5ま.5 D5す1 E5か1.5 r.5 | A4ぼ.5 C5く.5 D5わ1 r2 | D5で.5 D5す1.5 r2 | A4こ.5 C5こ.5 D5わ1 r2 | r1 C5ま.5 C5ち.5 D5で1 r1 | Bb4よ.5 D5る.5 F5わ1 r1 A5が.5 r.5 | G5よ.5 F5く.5 E5ふ.5 F5り.5 D5ま.5 D5す1.5 | "
        "D5た.5 D5べ.5 F5も.5 E5の.5 D5も1 r1 | r1 D5あ.5 C5り.5 A4ま.5 C5す1.5 | A4は.5 C5や.5 D5く1 r2 | G5た.5 E5い1 C#5で.5 D5す1.5 r.5",
    "黒い帯": R8(8),
    "だれかが先に": "r.5 A4と.5 A4お.5 D5い.5 F5ま1 E5ち.5 D5か.5 | E5ら1 r.5 C5と.5 C5ど.5 D5く.5 A4て.5 C5が.5 | D5み1 D5わ2 r1 | r4 | r.5 A4い.5 A4つ.5 D5も.5 G5だ1 F5れ.5 E5か.5 | F5が1 r.5 E5さ.5 D5き.5 C5に.5 D5よ1 | A4む3 r1 | r4 | "
              "r.5 Bb4だ.5 D5い.5 F5じ.5 F5な1 E5と.5 D5こ.5 | E5ろ1 C5に1 r.5 C5く.5 D5ろ.5 E5い.5 | F5お1 D5び2 r1 | r4 | r.5 Bb4ゆ.5 D5び.5 F5で.5 G5な1 F5ぞっ.5 E5て.5 | E5も1.5 r.5 E5つ.5 D5め.5 C#5た1 | D5い2.5 r1.5 | r4",
    "こわい言葉": "r.5 D5い.5 D5ち.5 D5ば.5 D5ん.5 F5こ.5 F5わ.5 F5い.5 | G5こ1 F5と.5 E5ば.5 E5お1 r.5 C5い.5 | D5れ.5 E5て2 r1.5 | r4 | r.5 D5ひ.5 D5と.5 D5り.5 D5で.5 G5よ.5 G5ん.5 G5で.5 | A5ひ1 G5と.5 F5り.5 F5で1 r.5 E5け.5 | F5し.5 E5て2 r1.5 | r4",
    "二通め": "r.5 D5げ.5 D5ん.5 F5き.5 E5に1 r1 | r4 | A4ぼ.5 C5く.5 D5わ1 r2 | r4 | A4こ.5 C5こ.5 D5わ1 r2 | r4 | r4 | r4",
    "すかしても": "A4ひ.5 D5に1 r.5 F5す.5 F5か.5 G5し.5 A5て.5 | G5も1.5 r1 F5す.5 F5か.5 G5し.5 | Bb5て.5 A5も3.5 | ~1 r3 | r1 A5く1 F5ろ.5 F5わ1.5 | r1 G5く.5 E5ろ.5 E5の1 r.5 C5ま.5 | D5ま3 r1 | r4 | "
             "r.5 A4あ.5 D5な.5 F5た.5 F5が1 G5く.5 A5れ.5 | A5た1.5 r.5 G5こ.5 F5と.5 G5ば1 | F5な1 E5の1 C5に1.5 r.5 | r4 | r.5 Bb4あ.5 D5な.5 G5た.5 G5の1 A5こ.5 Bb5え.5 | A5で1.5 r.5 G5き.5 F5こ.5 E5え1 | F5な1 D5い3 | ~2 r2",
    "帯がもどる": R8(4)}
NOTES = k.sung(SING); k.lead(NOTES)
# ============ 道具 ============
RG = np.random.default_rng(75)
hl, hr, wl, wr, sm, rg, ld = (s.gtr(n, 7500 + i) for i, n in enumerate(("hl", "hr", "wl", "wr", "sm", "rg", "ld")))
WORD = {"へいき": "F5:.5 E5:.5 C5:.5", "はなのさく": "A5:.5 G5:.5 F5:.5 G5:.5 E5:.5", "ほし": "G5:.5 Bb5:.5", "たくさん": "C5:.5 D5:.5 F5:.5 E5:.5", "かえり": "F5:.5 G5:.5 A5:.5"}
def ch_(g, q, d, sh, v=112, sp=.007, sl=0, sec=.07):
    """歪みの和音を1回。sl＝何半音下から、すべり上げるか"""
    F = g.fr(sh); j = g.R.normal(0, .003)
    for i, st in enumerate(sorted(F, reverse=True)): g.S[st].append([q + j + i * sp, max(.04, d - i * sp), GT.TU[st] + F[st], float(np.clip(v - i * 2 + g.R.normal(0, 2), 30, 126)), sl, sec, False])
MASK = []      # 黒い帯の所 (はじめの拍, 終わりの拍)
def black(q, txt, v=114, tight=.80, kit=True, crash=None, bv=112, hold=False, lone=True, S_=True):
    """黒い帯: 言葉の文字の数だけ、全員で同じ所を打つ。高さは、その言葉の旋律（2オクターブ下の5度の和音と、3オクターブ下の低音）。D＝いちばん低い、開いたレ"""
    t = q; first = True
    for w in txt.split():
        n, L = w.split(":"); L = float(L); d = L * (.95 if hold or L >= 1 else tight)
        if n == "D": ch_(hl, t, d, "0-0-0-x-x-x", v); ch_(hr, t + .004, d, "0-0-0-x-x-x", v - 2); s.add("bs", t, d, 38, bv); kit and s.hit("kt", t, "K", 118)
        elif n != "r":
            f = n2m(n) - 24 - 45; sh = f"x-{f}-{f + 2}-{f + 2}-x-x" if f > 1 else f"{f + 7}-{f + 7}-{f + 7}-x-x-x"; ch_(hl, t, d, sh, v + (4 if first else 0)); ch_(hr, t + .004, d, sh, v - 2); s.add("bs", t, d, n2m(n) - 36, bv + (4 if first else 0))
            if kit: s.hit("kt", t, "K", 122); s.hit("kc", t, "K", 118 if first else 106); S_ and s.hit("kt", t, "S", 120 if first else 106); S_ and s.hit("kc", t, "S", 104 if first else 88)
            if first and crash: s.hit("kt", t, crash, 108)
            if first: s.add("sub", t, .45, 26 + (n2m(n) - 26) % 12, 104)
            first = False
        t += L
    if lone: MASK.append((q, t))
    return t
def arp(g, b, sh, pat, v=84, L=2.6, a=0, e=4):
    """ばらして弾く。1文字＝弦の番号・b＝その形のいちばん低い弦・> 強く。音は、小節の終わりまで鳴らしておく"""
    F = g.fr(sh); T = pat.split(); N = len(T); lo = max(F)
    for i, tok in enumerate(T):
        q = i * 4 / N
        if tok == "." or not a - .01 <= q < e - .01: continue
        w = v + (9 if ">" in tok else 0)
        for j, c in enumerate(tok.replace(">", "")):
            st = lo if c == "b" else int(c)
            if st in F: g.note(b * 4 + q + j * .006, min(L, e - q), st, F[st], w - (4 if c not in "b1" else 0) + RG.normal(0, 3))
SHP = {"Dm9": "0-0-3-2-1-0", "Dm7": "0-0-0-2-1-1", "Am7": "x-0-2-0-1-0", "Bbmaj7": "x-1-3-2-3-1", "Bbmaj7#11": "x-1-3-2-3-0", "Bbmaj9": "x-1-0-2-1-1", "Gm9": "5-5-5-3-3-3", "Gm7/Bb": "x-1-0-0-3-1", "C6": "x-3-2-2-1-0", "C/E": "2-x-2-0-1-0", "F6": "3-x-3-2-3-1", "Fmaj7": "3-x-3-2-1-0", "A7sus4": "x-0-2-0-3-0", "A7": "x-0-2-0-2-0", "A7/C#": "x-4-2-0-2-0"}
def SH(b, i=0): return SHP[k.ch(b, i)]
def line(g, b, txt, v=100, tr=0, near=8, lo=1, hi=5):
    """1音ずつのギター。音:長さ。/ 下からすべって入る・^ 全音チョーキング・> 強く"""
    q = b * 4.0
    for w in txt.replace("|", " ").split():
        n, d = w.split(":"); d = float(d); m = n.rstrip("^/>")
        if m != "r":
            p = n2m(m) + tr; c = [(x, p - GT.TU[x]) for x in range(lo, hi + 1) if 0 <= p - GT.TU[x] <= 20]; st, f = min(c, key=lambda y: abs(y[1] - near)); near = .6 * near + .4 * f; a = v + (6 if q % 1 < .01 else 0) + (10 if ">" in n else 0) + RG.normal(0, 3)
            if "/" in n: g.note(q, .08, st, max(0, f - 2), a - 14); g.note(q + .08, d - .1, st, f, a)
            elif "^" in n: g.note(q, d * .98, st, f - 2, a, 2, .12)
            else: g.note(q + RG.normal(0, .005), d * .97, st, f, a)
        q += d
def D(b, v=1.0, st="kt", **I): s.dr(st, b, v=v, hum=.004, **I)
GM = {36: "K", 38: "S", 40: "S", 37: "SS", 48: "T1", 50: "T1", 45: "T2", 47: "T2", 43: "T3", 58: "T4", 46: "HH", 26: "HH", 42: "HC", 22: "HC", 44: "P", 49: "C1", 55: "C1", 57: "C2", 52: "C2", 51: "RD", 59: "RD", 53: "RB"}
def _gmd(f):
    m = mido.MidiFile(os.environ.get("GMD", "/tmp/vp25/gmd/groove") + "/" + f); o = []
    for tr in m.tracks:
        t = 0
        for x in tr:
            t += x.time
            if x.type == "note_on" and x.velocity > 0 and x.note in GM: o.append((t / m.ticks_per_beat, GM[x.note], x.velocity))
    return sorted(o)
ROCK, HALF, PUNK = _gmd("drummer7/session2/64_rock_145_beat_4-4.mid"), _gmd("drummer1/session1/202_rock-halftime_140_beat_4-4.mid"), _gmd("drummer1/session2/62_punk_144_beat_4-4.mid")
CY = {"RD": .70, "RB": .60, "HH": .66, "HC": .8, "C1": .78, "C2": .78, "SP": .7, "P": .8}
def real(R, b, src, n, v=1.0, drop=(), put=None, a=0.0, e=None):
    """本物の演奏の src 小節から n 小節ぶんを、b 小節へ。a〜e 拍だけ"""
    e = n * 4 if e is None else e
    for t, i, w in R:
        q = t - src * 4
        if a - .13 <= q < e - .13 and i not in drop: s.hit("kt", b * 4 + max(a, q), (put or {}).get(i, i), float(np.clip(w * v * CY.get(i, 1), 14, 127)))
# ============ 1. 一通め（手紙を、声に出して読む。伴奏は、澄んだギター1本。黒い帯の所だけ、全員が打つ） ============
b0 = AT["一通め"]
AP = ("b1> . 3 2 . 4 1 2", "b . 3 21> . 3 4 2", "b2> . 3 1 . 4 3 2", "b . 4 31> . 2 3 1")
for i in range(12): arp(rg, b0 + i, SH(b0 + i), AP[i % 4] if i < 11 else "b2> . 3 1 . . . .", 80 + i, e=4 if i < 11 else 1.5)
arp(rg, b0 + 11, SHP["A7sus4"], ". . . b2> 3 1 . .", 90)
for q, w in ((2 * 4 + 2, "へいき"), (4 * 4 + 2, "はなのさく"), (6 * 4 + 2, "ほし"), (8 * 4 + 3, "たくさん"), (10 * 4 + 2, "かえり")): black(b0 * 4 + q, WORD[w])
for a, e in MASK: k.cut("rg", a, e + .02)      # 黒い帯の所は、伴奏も消える
s.hit("kt", (b0 + 11) * 4 + 3, "T2", 70); s.hit("kt", (b0 + 11) * 4 + 3.5, "T4", 92); s.hit("kt", (b0 + 11) * 4 + 3.5, "K", 96)
# ============ 2. 黒い帯（リフ＝ぬりつぶされた言葉だけを、手紙の順に。3・休み・5・休み・2・4） ============
b0 = AT["黒い帯"]
def riff(b, low=False, v=114, end=None):
    r = "D" if low else "r"; T = f"{WORD['へいき']} {r}:.5 {WORD['はなのさく']} {r}:.5 {WORD['ほし']} {WORD['たくさん']}"
    if end is not None: T = " ".join(T.split()[:end])
    black(b * 4, T, v, tight=.9, kit=False, lone=False)
RK = "o.o.o.....o...o. ....o...o.o.o.o.".split()      # キック: 言葉のはじまりを、強く
def riffdr(b, first=False, fill=None):
    """半分の速さの太鼓。スネアは、2つの言葉（はなのさく・たくさん）のはじまりに来る"""
    D(b, K=RK[0], S="........O......."); D(b + 1, K=RK[1], S="........O......." if not fill else "................"); D(b, 1.0, "kc", K="O.......O......."); D(b + 1, .9, "kc", K="..........O.O...", S="........O.......")
    if first: s.hit("kt", b * 4, "C1", 116); s.hit("kt", (b + 1) * 4 + 2, "C2", 96)
    else: real(HALF, b, 33 if (b // 2) % 2 else 37, 2, .92, drop=("K", "S", "SS", "T1", "T2", "T3", "T4")); s.hit("kt", b * 4, "C1", 104)
    if fill: D(b + 1, **fill)
riff(b0); riffdr(b0, first=True); riff(b0 + 2, True); riffdr(b0 + 2); riff(b0 + 4, True, 116); riffdr(b0 + 4); riff(b0 + 6, True, 116); riffdr(b0 + 6, fill=dict(S="........O..o.oOO", T1="..........o.....", T4="............o..."))
line(ld, b0 + 4, "A4/>:3 D5:1 | E5:1.5 D5:.5 C5:2 | D5/>:3 G5:1 | F5:1.5 E5:.5 C5:1 A4:1", 104)
# ============ 3. だれかが先に（床の太鼓が、兵隊の足音のように、4つずつ歩く。返事は、ギターが、ぬりつぶされた言葉で） ============
b0 = AT["だれかが先に"]
real(PUNK, b0, 1, 11, .78, put={"T3": "T4"}); real(PUNK, b0 + 11, 13, 5, .82, put={"T3": "T4"}); s.hit("kt", b0 * 4, "C1", 96)
VB = ("r-----r-r-------", "r-----r-5---r-i-", "r-------r---r---", "r-----5-r-----i-")
for i in range(16):
    b = b0 + i; two = len(k.cs(b)) == 2; k.bl("bs", b, VB[i % 4] if not two else "r-----r-r-----i-", 92 + i // 4 * 2, lo=33)
    if two: arp(rg, b, SH(b, 0), "b2> . 3 1 . . . .", 82, e=2); arp(rg, b, SH(b, 1), ". . . . b2> . 3 1", 84)
    else: arp(rg, b, SH(b), ("b1> . 3 2 . 4 21 3", "b . 21> 3 . 4 1 2", "b2> . 3 1 . 4 3 21", "b . . 21> 3 . 4 2")[i % 4], 80 + i // 4 * 3)
for i, w in ((3, "へいき"), (7, "はなのさく"), (11, "ほし"), (15, "たくさん")): line(ld, b0 + i, f"r:{1 if w != 'はなのさく' else .5} " + WORD[w].replace(":.5", ":.5", 1) + (" r:1" if w == "ほし" else ""), 92, tr=-12)
# ============ 4. こわい言葉（四角の中に、いちばんこわい言葉を入れる。左右の壁が、低くのびてくる） ============
b0 = AT["こわい言葉"]
PW = {"Bbmaj7": "x-1-3-x-x-x", "Bbmaj9": "x-1-3-x-x-x", "C6": "x-3-5-5-x-x", "A7sus4": "x-0-2-2-x-x", "A7": "x-0-2-2-x-x", "Gm9": "5-5-5-x-x-x", "Dm9": "0-0-0-x-x-x", "Dm7": "0-0-0-x-x-x", "C/E": "2-3-5-5-x-x", "Fmaj7": "3-3-3-x-x-x", "A7/C#": "x-4-7-6-x-x", "Am7": "x-0-2-2-x-x"}
WR = {"Bbmaj7": "x-1-3-x-3-x", "Bbmaj9": "x-1-3-5-3-x", "C6": "x-3-5-5-3-x", "A7sus4": "x-0-2-0-3-x", "A7": "x-0-2-0-2-x", "Gm9": "5-5-5-7-x-x", "Dm9": "0-0-0-2-1-x", "Dm7": "0-0-0-2-1-x", "C/E": "x-x-2-5-5-3", "Fmaj7": "3-3-3-5-x-x", "A7/C#": "x-4-2-2-x-x", "Am7": "x-0-2-0-1-x"}
def wall(b, pl, pr=None, v=104, i=None):
    for j in range(len(k.cs(b))) if i is None else (i,):
        w = 16 // len(k.cs(b)); f = lambda p: "." * (j * w) + p[j * w:(j + 1) * w]
        if set(f(pl)) != {"."}: wl.pat(b, PW[k.ch(b, j)], f(pl), v, .98, .010)
        if set(f(pr or pl)) != {"."}: wr.pat(b, WR[k.ch(b, j)], f(pr or pl), v - 2, .98, .012)
real(PUNK, b0, 24, 2, .84, put={"T3": "T4"}); real(PUNK, b0 + 2, 17, 1, .84, put={"T3": "T4"}); real(PUNK, b0 + 4, 26, 2, .9, put={"T3": "T4"}); real(PUNK, b0 + 6, 19, 1, .9, put={"T3": "T4"})
for i in (0, 1, 2, 4, 5, 6): wall(b0 + i, "D...............", v=92 + i * 2); k.bl("bs", b0 + i, "r-r-r-r-r-r-r-r-" if i > 3 else "r-----r-r-----r-", 98 + i, lo=33); arp(rg, b0 + i, SH(b0 + i), "b1> . 3 2 . 4 21 3", 86)
black((b0 + 3) * 4 + .5, "Bb4:.5 A4:.5 G#4:1", 114, lone=False, crash="C2"); D(b0 + 3, S="............o.oo", T4="..........o.....")
black((b0 + 7) * 4, "Bb4:.5 A4:.5 G#4:.5 A4:.5 Bb4:.5 B4:.5 C5:.5 C#5:.5", 116, lone=False)
# ============ 5. 二通め（同じ手紙の形。黒い所のほうが、多い） ============
b0 = AT["二通め"]
for i in (0, 2, 4): arp(rg, b0 + i, SH(b0 + i), AP[i % 4], 92, e=3 if i == 0 else 2)
black(b0 * 4 + 3, "C5:.5 D5:.5 A4:.5 C5:.5 D5:1 E5:1.5", 114, hold=False, lone=False); D(b0 + 1, T1="..............o.", T4="...............o")
black((b0 + 2) * 4 + 2, WORD["へいき"] + " r:.5 D5:.5 D5:1", 115, lone=False); D(b0 + 3, S="........o.o.oooo", K="........o...o...")
black((b0 + 4) * 4 + 2, WORD["はなのさく"] + " r:.5 C5:.5 C5:.5 D5:1", 116, lone=False); D(b0 + 5, S="............o.oo", T4="..............oo")
black((b0 + 6) * 4, "Bb4:.5 D5:.5 F5:1 G5:.5 Bb5:.5 A5:.5 r:.5 G5:.5 F5:.5 E5:.5 F5:.5 D5:.5 D5:.5", 118, lone=False, crash="C1"); D(b0 + 7, S="............oOOO", K="............o.o.", T4="............o.o.")
# ============ 6. すかしても（サビ。はじめの8小節は、半分の速さで大きく。あとの8小節で、走りだす） ============
b0 = AT["すかしても"]
real(HALF, b0, 33, 7, .98, drop=("K", "SS")); real(ROCK, b0 + 8, 16, 7, .95, drop=("K",))
KH = ("O.......OO......", "..O...O...O.....", "O.........O.....", "..O...O.O.....O.", "O.......OO......", "..O...O...O.....", "O.........O..O..", "O...............")
KR = ("O.....O.O....O..", "O.....O...O.O...", "O.....O.O....O..", "O..O..O...O.....", "O.....O.O....O..", "O.....O...O.O...", "O.....O.O.....O.", "O.....O.O.......")
WP = ("D.........d.D...", "D.......D.....d.", "D.........d.D...", "D.......D.......")
WQ = ("D...d.d.D...d.du", "D...d.d.D.d.d.du", "D...d.d.D...d.du", "D.d.d.d.D.d.d...")
for i in range(16):
    b = b0 + i; h = i < 8; D(b, K=(KH if h else KR)[i % 8]); wall(b, (WP if h else WQ)[i % 4] if i != 15 else "D...............", v=104 if h else 107)
    k.bl("bs", b, ("r---------r-r---", "r-------r-----i-", "r---------r-r-5-", "r-------r-----i-")[i % 4] if h else ("r-r-r-r-r-r-r-r-", "r-r-r-r-r-r-R-i-", "r-r-r-r-r-r-r-5-", "r-r-r-r-R-r-7-i-")[i % 4] if i != 15 else "r-------r-r-R-r-", 104, lo=33)
    if not h:
        S_ = SHP | {"Dm9": SHP["Dm7"], "Fmaj7": "3-x-3-2-1-1"}; P_ = "D...d.uDu.d.d.u." if i != 15 else "D..............."
        if len(k.cs(b)) == 1: sm.pat(b, S_[k.ch(b)], P_, 92, .97, .016)
        else: sm.pat(b, S_[k.ch(b, 0)], "D...d.u.", 92, .97, .016); sm.pat(b, S_[k.ch(b, 1)], "........D.d.d.u.", 92, .97, .016)
for i, t in ((0, "C1"), (4, "C2"), (8, "C1"), (12, "C2")): s.hit("kt", (b0 + i) * 4, t, 114)
D(b0 + 7, S="........O..ooOOO", T1="........o.......", T2=".........oo.....", T4="..............oo"); D(b0 + 15, S="....O...O.o.oOOO", T4="............o.o.", K="O.......O.......")
line(ld, b0 + 3, "r:1.5 F5/>:.5 E5:.5 C5:1.5", 102); line(ld, b0 + 7, "r:.5 A5/>:.5 G5:.5 F5:.5 G5:.5 E5:1.5", 104, near=12); line(ld, b0 + 11, "r:1.5 C5:.5 D5:.5 F5:.5 E5/>:1", 102); line(ld, b0 + 15, "r:2 G5/>:.5 Bb5:1.5", 106, near=12)
# ============ 7. 帯がもどる（リフ。さいごの一打で、ぷつんと止まる。次は、まっ黒な手紙） ============
b0 = AT["帯がもどる"]
riff(b0, True, 116); riffdr(b0); riff(b0 + 2, True, 118); riffdr(b0 + 2, fill=dict(S="........O.O.O.O.", T4="........o.o.o.o.")); s.hit("kt", (b0 + 2) * 4, "C2", 110)
line(ld, b0, "A4/>:3 D5:1 | E5:1.5 D5:.5 C5:2 | F5/>:3 G5:1", 104)
for st in s.P:
    if st != "mel": k.cut(st, (b0 + 4) * 4 - .06, 1e9)
# ============ 調声 ============
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]; mk = ""
    if n == "すかしても":
        if L >= .95 or x["head"]: mk += "!"
        if up and x["midi"] >= x["prev"] + 4 and L >= .9: mk += "/"
        return mk + ("~" if L >= 1.4 else "")
    if n in ("一通め", "二通め"): return ("?" if L <= .5 and not x["head"] else "") + ("~" if L >= 1.4 else "")
    return ("!" if x["head"] else "?" if L <= .5 and x["pos"] % 1 > .01 else "") + ("/" if up and x["midi"] >= x["prev"] + 5 and L >= .9 else "") + ("~" if L >= 1.9 else "")
VX = k.vox(); VX.N["voc"] = NOTES; PCS = lambda b, d=0: [x for x in pcs(k.at(b)) if not (k.at(b).split("/")[0].endswith(("maj7", "maj9", "#11")) and x == split_(k.at(b))[0] and d >= .45)] or pcs(k.at(b))
CN = [e for e in NOTES if AT["すかしても"] * 4 - .1 <= e[0] < FIN("すかしても")]; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN; VX.N["voc2"] = sorted(VX.under(NOTES, PCS, (AT["すかしても"] + 8) * 4 - .1, FIN("すかしても")))
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({"一通め": (-.24, -.1), "だれかが先に": (-.1, .06), "こわい言葉": (.06, .22), "二通め": (0, .1), "すかしても": (.24, .34)}); CL = dict(hCons=1.9, zCons=2.0, sCons=1.3, consMain=1, burst=1.1)
    if W("voc"): VX.sing("voc", NOTES, "clear", tune, {"verse": 9, "pre": 12, "chorus": 15, "bridge": 9}, DY, more=dict(human=.18) | CL)
    if W("dbl1"): VX.sing("dbl1", CN, "clear", tune, {"chorus": 10}, [], human=.42, more=SV_(.2, .985) | dict(zCons=1.2))
    if W("dbl2"): VX.sing("dbl2", CN, "clear", tune, {"chorus": 10}, [], human=.42, more=SV_(.2, 1.02) | dict(zCons=1.2))
    if W("voc2"): VX.sing("voc2", VX.N["voc2"], "clear", lambda x: "", {"chorus": 9}, [], human=.3, more=SV_(.4, .97) | dict(zCons=1.2))
k.melodize(NOTES)
# ============ 混ぜる ============
LOUD = {"一通め": -14.6, "黒い帯": -11.4, "だれかが先に": -15, "こわい言葉": -13.2, "二通め": -12.6, "すかしても": -11.2, "帯がもどる": -11.2}
KTGT = [-5.5, 0, -1.6, -3.4, -3.8, -4.4, -5.8, -9, -14]; TOP = 0.0; MONO = 130; KICKS = ("kt", "kc"); BASSES = ("bs",); LEADS = {"黒い帯": ["ld"], "帯がもどる": ["ld"], "*": []}; SKIP = ("mel",); FADE = .5; RAMP = .02; LUFS = -13.5; DESC = "仮（重音テトの、手紙のロック。ぬりつぶされた言葉の所だけ、バンド全員が、文字の数だけ打つ）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    return {"kt": d(lv=-16.8, eq=[("pk", 400, -2, 1), ("hs", 5000, 2)], tr=(2, 0), peak=15, rm=-18, pl=-24), "kc": d(lv=-22, tr=(2, -1), rm=-26), "bs": d(lv=-16, eq=[H(34), ("pk", 230, -1.5, 1), ("pk", 850, 2, .8)], comp=(3, 2.3, 16, 140), peak=14, duck=.8, rm=-27), "sub": d(lv=-25, eq=[H(25), ("lpf", 900)], duck=1),
        "hl": d(lv=-18.5, eq=[H(80), ("pk", 270, -2, 1), ("pk", 1800, 2, .8), ("pk", 3400, -1, 1), ("hs", 9000, -1.5)], pan=-.85, rm=-22, pl=-24, hl=-27), "hr": d(lv=-18.5, eq=[H(80), ("pk", 270, -2, 1), ("pk", 1800, 2, .8), ("pk", 3400, -1, 1), ("hs", 9000, -1.5)], pan=.85, rm=-22, pl=-24, hl=-27),
        "wl": d(lv=-21, eq=[H(85), ("pk", 300, -2, 1), ("pk", 3200, -1.5, 1), ("hs", 9000, -1.5)], pan=-.85, rm=-23, pl=-25, hl=-28, au={"こわい言葉": -3}, **vk(2500, 5)), "wr": d(lv=-21, eq=[H(85), ("pk", 300, -2, 1), ("pk", 3200, -1.5, 1), ("hs", 9000, -1.5)], pan=.85, rm=-23, pl=-25, hl=-28, au={"こわい言葉": -3}, **vk(2500, 5)),
        "sm": d(lv=-23, eq=[H(180), ("hs", 7000, 1)], w=1.1, pan=.2, rm=-24, pl=-20, hl=-24, **vk(2500, 3)), "rg": d(lv=-17, eq=[H(80), ("pk", 260, -1.5, 1), ("hs", 7500, 1)], w=1.05, pan=-.1, rm=-20, pl=-17, hl=-18, au={"だれかが先に": -1.5, "こわい言葉": -3}, **vk(2500, 2)),
        "ld": d(lv=-19.5, eq=[H(180), ("pk", 3000, -2.5, 1), ("hs", 6500, -3)], pan=.12, w=.8, rm=-23, pl=-17, hl=-19), "_verbduck": dict(pl=1.5, hl=1.5, rm=.5)} | ({} if vocal else {"mel": d(lv=-18)})
VOX = dict(vx=VX, main="voc", duo=[("dbl1", -13.5, -.85, .2), ("dbl2", -13.5, .85, .2)], hold=2.0, bright=0, air=-16.5, back=[("voc2", 8, .75)], target={"*": 2.0, "一通め": 2.6, "だれかが先に": 2.9, "こわい言葉": 2.0, "二通め": 2.0, "すかしても": 1.8}, plate={"*": -19, "一通め": -17, "だれかが先に": -18}, hall={"*": -26, "一通め": -22, "だれかが先に": -24})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
songrun.main(globals())
