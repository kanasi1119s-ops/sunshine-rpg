#!/usr/bin/env python3
# U17-80「カウントダウン」（仮）— 重音テト（キュート）の、今のハウス（声がつっかえる「スタッターハウス」）。128・ホ長調
# 2026-12-29 0:20 「スキャンダル・カウントダウン・ハニートラップ・マスカレード・ラストダンス」に「良い」「全部」。その2曲め
# 物語: 年が変わる夜の港。人ごみで、はぐれないように、きみのそでをつかんだ。友だちのまま、十年めの冬。春が来たら、きみはいない。
#   十年ずっと言えなかった。あと十秒で、言えるかな。10・9・8……。ゼロで、花火が上がる。「好き」の二文字は、花火の音に消えた。きみが耳を寄せて、「もう一回 言って」。
#   （後半）けむりが流れて、静かになる。もう一回、と言われても、「す」から先が出ない。……ほんとは、ぜんぶ、聞こえていた。
# この曲だけのもの:
#   ① 細かく切った声「す・す・す……」が、曲の主役。「好き」が言えなくて、つっかえている声。「き」は、最後まで出てこない
#   ② 10から1まで、1小節ずつ数える。1つ数えるたびに、楽器が1つ消える（10個 → 1個）。低い音も、1段ずつ下りる。ゼロで、全部が鳴る
#   ③ 十年と、十秒。歌の「十」と、数える「じゅう」が、同じ所で始まる
#   ④ 人ごみの音は、テトの歌声を細かく切って、80人ぶん重ねたもの
# 使わないもの: 歪んだギター・クラップ・上がっていく効果音（花火の「ヒュー」も）・ジャズ・やまびこ・オーケストラの楽器。題名の言葉は、歌詞に出さない
from pk_lib import *
import modern
TITLE = "カウントダウン（仮）"; BPM = 128
SC = [("す", 8), ("港", 16), ("十", 10), ("花火", 16)]
KIND = {"す": "intro", "港": "verse", "十": "pre", "花火": "chorus"}
k = Kit(BPM, SC, KIND, "/tmp/song80", seed=180, sw16=.05, tail=3.5); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z; nm = songvoc.nm
for n, p in dict(kh="house", kg="garage2", sub=36, ab=40, fp=67, gp=78, fc=80, ss=79, pc=115, pad=84, dp=85, gl=81, oj=91, mel=88).items(): s.use(n, p, **(dict(opt=dict(pump=0, close=1)) if n == "ss" else dict(opt=dict(pump=0)) if n == "fc" else dict(opt=dict(echo=0)) if n in ("pc", "gl") else {}))
s.use("fw", "firework", fo=dict(seed=5)); s.use("cr", "crowd", fo=dict(seed=21, src="/tmp/song79/stems/voc.flac"))
HC = "Amaj9|B/A|G#m7|C#m7"
k.chords({"す": HC + "|" + HC, "港": "Eadd9|Emaj9|C#m7|C#m7|Amaj9|Amaj9|F#m9|B9sus4|C#m7|G#m7|Amaj9|Am6|E/G#|C#m7|F#m9|B9sus4", "十": "E|B/D#|C#m7|G#m7/B|Amaj9|E/G#|F#m7b5|E|G#7/D#|C#m7", "花火": HC + "|" + HC + "|" + HC + "|F#m9|Am6|E/G#|B9sus4"})
# ============ 歌 ============
R8 = lambda n: " | ".join(["r4"] * n)
SING = {
    "す": R8(7) + " | r2.5 B4は.5 B4ぐ.5 C#5れ.5",
    "港": "E5な1 C#5い.5 B4よ1 B4お.5 G#4に1 | ~1 r1.5 G#4そ.5 B4で.5 B4お.5 | C#5つ.5 E5か1 E5ん.5 C#5だ2 | ~1.5 r1.5 G#4と.5 B4も.5 | C#5だ1 C#5ち.5 B4の1 B4ま.5 G#4ま1 | ~1 r1 G#4じゅ.5 G#4う.5 B4ね.5 B4ん.5 | C#5め.5 B4の.5 E5ふ1.5 C#5ゆ1.5 | ~1.5 r1.5 E5は.5 C#5る.5 | "
          "C#5が.5 E5き1 E5た.5 C#5ら2 | ~.5 r1.5 B4き.5 C#5み.5 D#5わ1 | E5い1 G#5な1.5 E5い1.5 | ~2 r.5 B4な.5 A4に.5 A4も.5 | G#4し.5 B4ら1 B4ず.5 G#4に2 | ~.5 r1.5 E5そ.5 C#5ら.5 B4お1 | C#5み.5 B4て1 A4る2.5 | ~1.5 r2.5",
    "十": "r1 B4じゅ.5 B4う.5 E5ね1 F#5ん1 | ~1 r.5 F#5ず.5 r.25 D#5と1.75 | ~.5 r.5 E5い.5 E5え.5 E5な.5 E5か.5 r.25 C#5た.75 | ~2 r2 | r1 C#5じゅ.5 C#5う.5 E5びょ1 E5お1 | ~1 E5で1 E5い.5 G#5え1.5 | ~1 E5る1 C5か.5 E5な1.5 | ~2 r2 | r4 | r4",
    "花火": R8(3) + " | r3 G#5は.5 F#5な.5 | E5び1 C#5の.5 C#5お.5 E5と1 E5に1 | r.5 D#5き.5 F#5え1 F#5た1 D#5に.5 D#5も.5 | B4じ3 r1 | r4 | " + R8(3) + " | r2.5 E5み.5 E5み.5 F#5お.5 | G#5よ1 F#5せ.5 E5て1.5 r.5 C#5き.5 | E5み.5 E5が2.5 r1 | r.5 B4も.5 B4お.5 E5い.5 r.25 E5か.75 C#5い1 | E5い.5 r.25 F#5て1.75 r1.5"}
NOTES = k.sung(SING); k.lead(NOTES)
CNT = [("じゅう", "E4 G#4 B4"), ("きゅう", "F#4 B4 D#5"), ("はち", "E4 G#4 C#5"), ("なな", "F#4 B4 D#5"), ("ろく", "E4 G#4 C#5"), ("ご", "E4 G#4 B4"), ("よん", "E4 A4 C5"), ("さん", "E4 G#4 B4"), ("に", "F#4 C5 D#5"), ("いち", "E4 G#4 C#5")]
def crowdvoice(j):
    """みんなで数える声（和音の3つの高さを、3人で分ける）"""
    o = []
    for i, (w, T) in enumerate(CNT):
        S = re.findall(r"[ぁ-ゖ][ゃゅょ]?", w); b = (AT["十"] + i) * 4; L = [.45, .5] if len(S) == 2 else [.9]
        for n_, y in enumerate(S): o.append((b + sum(L[:n_]), L[n_], n2m(T.split()[j]), y))
    return o
VCH = []
STU = ([(0, 1, "E5"), (2, 1, "E5"), (3, 1, "E5"), (5, 1, "E5"), (7, 1, "G#5"), (9, 2, "G#5"), (12, 1, "F#5"), (14, 2, "E5")], [(0, 1, "F#5"), (2, 1, "F#5"), (3, 1, "F#5"), (5, 1, "F#5"), (7, 1, "D#5"), (9, 3, "B4")],
       [(0, 1, "D#5"), (2, 1, "D#5"), (3, 1, "D#5"), (5, 1, "D#5"), (7, 1, "F#5"), (9, 2, "F#5"), (12, 1, "G#5"), (14, 2, "F#5")], [(0, 1, "E5"), (2, 1, "E5"), (3, 1, "E5"), (5, 3, "C#5")])
def stu(b, i, only=None, w="す"): [VCH.append((b * 4 + q / 4, L / 4 * 1.1, n2m(p), w)) for n_, (q, L, p) in enumerate(STU[i % 4]) if only is None or n_ in only]
# ============ 道具 ============
RG = np.random.default_rng(180)
def ch(st, b, pat, v, lo=54, hi=71, n=4, gate=.9, reg=None, **o): k.comp(st, b, pat, v=v, reg=reg or st, lo=lo, hi=hi, n=n, gate=gate, **o)
def dr(st, b, v=1.0, **K): s.dr(st, b, v=v, hum=.0025, **K)
def bass(st, b, pat, v=100, lo=None, gate=.92): k.bl(st, b, pat, v, gate=gate, lo=lo)
def sus(st, b, v, lo=54, hi=72, **o): ch(st, b, "O_______________" if len(k.cs(b)) == 1 else "O_______O_______", v, lo, hi, gate=1.0, **o)
FP = ("O_____O_..O_____", "O__O__O_..O_O___")      # ふわふわした、近いピアノの和音（2小節で1まわり）
FI, BO = "O...O...O...O...", "..x...x...x...x."
HA = ("x.-xx.-.x.-xx.-x", "x.-xx.-.x.-xx.xx"); RIM = ("....x.......x...", "....x.....-.x..-")
# ============ 1. す（言えない声だけ。うしろに、低くのびる音と、人ごみ。5小節めから、遠くで太鼓が鳴る） ============
b0 = AT["す"]
stu(b0, 0, (0, 2)); stu(b0 + 1, 1, (0, 1, 2)); stu(b0 + 2, 2, (0, 1, 2, 3)); stu(b0 + 3, 3)
for i in range(4, 8): stu(b0 + i, i)
s.add("cr", b0 * 4, 24 * 4, 60, 100); s.add("dp", b0 * 4, 16, n2m("E3"), 70); s.add("dp", b0 * 4, 16, n2m("B3"), 66)
for i in range(8):
    b = b0 + i; i >= 2 and ch("fp", b, FP[i % 2] if i < 7 else "O_____O_........", 74 + i * 2, 54, 71); i >= 4 and dr("kh", b, .9, K=FI if i < 7 else "O...O...........", H="................" if i < 6 else HA[i % 2] if i < 7 else "x.-xx.-."+"........"); i >= 4 and sus("fc", b, 70, 54, 70) if i < 7 else None; i >= 4 and bass("sub", b, "r---------------" if i < 7 else "r-------........", 92, 28)
s.add("dp", (b0 + 4) * 4, 14, n2m("E3"), 66)
# ============ 2. 港（近いピアノと、やわらかい四つ打ち。9小節めから、細かいハットと、光る粒） ============
b0 = AT["港"]
for i in range(16):
    b = b0 + i; ch("fp", b, FP[i % 2] if i != 11 else "O_______________", 84 if i < 8 else 88, 54, 71, avoid=(69,) if i in (14,) else ()); bass("sub", b, ("r-----r-..r-r---", "r-----r-..r-----")[i % 2] if i not in (11, 15) else "r-------........", 96, 28)
    if i not in (11, 15): dr("kh", b, .9 if i < 8 else .96, K=FI, SS=RIM[i % 2] if i >= 4 else "................", H="................" if i < 8 else HA[i % 2])
    if i == 15: dr("kh", b, .95, K="O...O...........", H="x.-xx.-."+"........")
    if i >= 8: sus("pad", b, 66, 57, 74); i != 11 and s.six("gl", b, {"C#m7": ". . E5 . . G#5 . . B5 . . G#5 . . . .", "G#m7": ". . D#5 . . F#5 . . B5 . . F#5 . . . .", "Amaj9": ". . E5 . . G#5 . . B5 . . C#6 . . . .", "E/G#": ". . E5 . . G#5 . . B5 . . G#5 . . . .", "F#m9": ". . E5 . . A5 . . G#5 . . E5 . . . .", "B9sus4": ". . E5 . . F#5 . . . . . . . . . ."}[k.ch(b)], v=70, d=.4)
    if i in (3, 7): stu(b, 1, (0, 1, 2)) if i == 3 else VCH.extend([((b * 4 + 2 + q / 4), .28, n2m("F#5"), "す") for q in (0, 1)])
# ============ 3. 十（10個の音で始めて、1つ数えるたびに、1つ消える） ============
b0 = AT["十"]; ORDER = ["hat", "gl", "rim", "ab", "fc", "kick", "pad", "fp", "sub"]      # この順に消える（10では全部、2では低い音だけ、1では声だけ）
GA = {"E": "E5 B5 G#5 E5", "B/D#": "D#5 B5 F#5 D#5", "C#m7": "E5 B5 G#5 E5", "G#m7/B": "D#5 B5 F#5 D#5"}
for i in range(10):
    b = b0 + i; on = lambda x: ORDER.index(x) >= i; c = k.ch(b); v = 1.0
    on("kick") and dr("kh", b, 1.0, K=FI); on("hat") and dr("kh", b, 1.0, H=HA[0], O=BO); on("rim") and dr("kh", b, 1.0, SS=RIM[i % 2]); on("gl") and s.six("gl", b, " ".join(GA[c].split() * 4), v=70, d=.3)
    on("ab") and bass("ab", b, "..r...r...r...r.", 100, 28, gate=.8); on("fc") and sus("fc", b, 90, 54, 71); on("pad") and sus("pad", b, 72, 57, 74); on("fp") and ch("fp", b, FP[i % 2] if i < 7 else "O_______________", 90, 54, 71); on("sub") and s.add("sub", b * 4, 3.8, k.rt(c, (40, 39, 37, 35, 33, 32, 30, 28, 27, 25)[i]), 98)
i7 = b0 + 9
# ============ 4. 花火（ゼロ。つっかえた声が、広い和音の上ではねる。歌の所は、うしろへ下がる） ============
b0 = AT["花火"]
SB = ("..O...O...O...O.", "..O...O...O..OO.")
AR = {"Amaj9": "E5 E6 C#5 C#6 G#5 G#6 E5 E6", "B/A": "D#5 D#6 B4 B5 F#5 F#6 D#5 D#6", "G#m7": "D#5 D#6 B4 B5 F#5 F#6 D#5 D#6", "C#m7": "E5 E6 C#5 C#6 G#5 G#6 E5 E6"}
for i in range(16):
    b = b0 + i; sing = 4 <= i < 8 or i >= 12
    if i < 12: dr("kh", b, 1.0, K=FI, H=HA[i % 2], O=BO, SS=RIM[i % 2]); dr("kg", b, .9, S="....x.......x..." if i >= 8 else "................", P="-=x=-=x=-=x=-=x="); bass("sub", b, "r---------------" if i % 4 != 3 else "r-------r---r-i-", 100, 28); bass("ab", b, "..r...r...r...r." if i % 4 != 3 else "..r...r...r..ri.", 104, 28, gate=.8); sus("fc", b, 92 if not sing else 80, 54, 71); ch("ss", b, SB[i % 2], 92 if not sing else 80, 55, 71, gate=.62); ch("fp", b, FP[i % 2], 80, 54, 71)
    if not sing: stu(b, i) if i < 12 else None
    if 8 <= i < 12: s.six("oj", b, " ".join(AR[k.ch(b)].split() * 2), v=76, d=.2)
    if i in (5, 6): VCH.extend([(b * 4 + 3.25 + q / 4, .27, n2m(p), "す") for q, p in ((0, "B4"), (1, "D#5"), (2, "F#5"))] if i == 6 else [])
    if i == 7: stu(b, 3)
    if i in (12, 13): dr("kh", b, .9, K="O.......O......." if i == 12 else "O...............", H="................"); sus("fc", b, 84, 54, 71); sus("pad", b, 74, 57, 74); bass("sub", b, "r---------------", 98, 28); ch("fp", b, "O_______________", 84, 54, 71)
for q, p, v in ((0, 36, 124), (6, 41, 84), (10, 36, 106), (10.5, 60, 90), (16, 36, 118), (27, 41, 84), (32, 36, 122), (32.6, 60, 100), (38, 41, 90), (42, 36, 106), (48, 41, 96), (48.7, 60, 100), (52, 41, 76), (57, 60, 74)): s.add("fw", b0 * 4 + q, 1, p, v)
s.add("cr", b0 * 4, 14 * 4, 60, 86); VCH.extend([(b0 * 4 + 62.75 + q / 4, .27, n2m("E5"), "す") for q in (0, 2, 3)])
s.hit("kh", b0 * 4, "C1", 110); s.hit("kh", (b0 + 8) * 4, "C2", 104)
# ============ 編集 ============
BLINK = [((AT["十"] + 9) * 4 + 1.6, 2.38), (AT["花火"] * 4 + 63.5, .5)]
EDIT = [((AT["す"] + 4) * 4, 8, "lpf", 420, 900), ((AT["す"] + 6) * 4, 6, "lpf", 900, 9000), ((AT["港"] + 15) * 4 + 2, 1, "stop")]
k.quiet((AT["す"] + 7) * 4 + 2.4, AT["港"] * 4 - .02, keep=("cr",)); k.quiet((AT["港"] + 15) * 4 + 3, AT["十"] * 4 - .02, keep=("cr",))
# ============ 調声 ============
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]; mk = ""
    if n == "花火": return ("!" if L >= .95 or x["head"] else "") + ("/" if up and x["midi"] >= x["prev"] + 3 and L >= .9 else "") + ("~" if L >= 1.4 else "")
    if n == "十": return ("!" if L >= .9 else "") + ("/" if up and L >= .9 else "") + ("~" if L >= 1.4 else "")
    return ("?" if L <= .5 and not x["head"] else "") + ("/" if up and x["midi"] >= x["prev"] + 3 and L >= .9 else "") + ("~" if L >= 1.4 else "")
VX = k.vox(); VX.N["voc"] = NOTES; PCS = lambda b, d=0: [x for x in pcs(k.at(b)) if not (k.at(b).split("/")[0].endswith(("maj7", "maj9")) and x == split_(k.at(b))[0] and d >= .45)] or pcs(k.at(b))
CN = [e for e in NOTES if AT["十"] * 4 <= e[0] < (AT["花火"] + 14) * 4]; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN; VX.N["voc2"] = sorted(VX.under(NOTES, PCS, (AT["花火"] + 3) * 4 - .1, (AT["花火"] + 13) * 4)); C3 = [crowdvoice(j) for j in range(3)]; [VX.N.__setitem__(f"cn{j}", C3[j]) for j in range(3)]
VO = "cute"
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({"す": (-.24, -.24), "港": (-.26, -.1), "十": (-.02, .26), "花火": (.22, .2)}); CL = dict(hCons=1.9, zCons=2.0, sCons=1.3, consMain=1, burst=1.1)
    if W("voc"): VX.sing("voc", NOTES, VO, tune, {"verse": 7, "pre": 10, "chorus": 12, "intro": 6}, DY, more=dict(human=.18) | CL)
    if W("dbl1"): VX.sing("dbl1", CN, VO, tune, {"chorus": 9, "pre": 8}, [], human=.42, more=SV_(.2, .985) | dict(zCons=1.2))
    if W("dbl2"): VX.sing("dbl2", CN, VO, tune, {"chorus": 9, "pre": 8}, [], human=.42, more=SV_(.2, 1.02) | dict(zCons=1.2))
    if W("voc2"): VX.sing("voc2", VX.N["voc2"], VO, lambda x: "", {"chorus": 8, "pre": 7}, [], human=.3, more=SV_(.4, .97) | dict(zCons=1.2))
    for j, f_ in enumerate((.93, 1.0, 1.05)):
        if W(f"cn{j}"): VX.sing(f"cn{j}", C3[j], VO, lambda x: "!", {"pre": 0}, [], human=.6, more=SV_(.1, f_) | CL)
    if W("vch"): VX.chops("vch", VCH, gate=.4, lead=.085, voice=VO, tune=lambda x: "", vib={"intro": 0, "verse": 0, "chorus": 0}, dyn=[], human=.1, more=dict(sCons=1.2, formant=1.03))
s.use("vch", 87); s.ev["vch"] = []
k.melodize(NOTES)
# ============ 混ぜる ============
LOUD = {"す": -15.5, "港": -14.6, "十": -13.2, "花火": -10.8}
KTGT = [-2.5, 0, -3, -4.4, -4.8, -5.2, -6.4, -8.4, -12]; TOP = 0.0; MONO = 130; KICKS = ("kh",); BASSES = ("sub", "ab"); LEADS = {"*": []}; SKIP = ("mel", "vch", "fw", "cr"); FADE = 1.0; RAMP = .02; LUFS = -13.5; DESC = "仮（重音テトの、今のハウス。10から1まで数えるたびに、楽器が1つずつ消えて、ゼロで花火が上がる）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    C = {"kh": d(lv=-16.5, tr=(2.5, -1), peak=16, rm=-27, pl=-32), "kg": d(lv=-23, tr=(2, -1), rm=-26, pl=-26), "sub": d(lv=-18, eq=[H(25), ("lpf", 700)], duck=6), "ab": d(lv=-20, eq=[H(60), ("pk", 260, -2, 1)], w=.7, lo=180, duck=4, rm=-30), "fp": d(lv=-19.5, eq=[H(120), ("pk", 300, -2.5, 1), ("hs", 4500, 3)], w=1.05, duck=3.5, rm=-22, pl=-19, hl=-22, au={"花火": -4}, **vk(2100, 2)),
        "fc": d(lv=-19, eq=[H(180), ("pk", 400, -2, 1), ("hs", 7000, -2)], w=1.2, duck=7, pl=-20, hl=-23, au={"す": -4, "十": -2}, **vk(2300, 4)), "ss": d(lv=-20.5, eq=[H(220), ("pk", 420, -2, 1), ("hs", 8000, -3)], w=1.15, duck=2, rm=-28, pl=-21, hl=-26, **vk(2300, 4)), "pad": d(lv=-24, eq=[H(220), ("pk", 380, -2, 1)], w=1.25, duck=5, pl=-19, hl=-20, **vk(2000, 3)), "dp": d(lv=-22, eq=[H(80)], w=1.2, pl=-14, hl=-12), "gl": d(lv=-25, eq=[H(400), ("hs", 9000, -2)], w=1.15, pan=.15, duck=2, pl=-16, hl=-17), "oj": d(lv=-24, eq=[H(400), ("hs", 9000, -2)], w=1.1, pan=-.15, duck=2, pl=-18, hl=-20),
        "fw": d(lv=-17, eq=[H(34)], peak=14, w=1.1, rm=-24, pl=-18, hl=-14), "cr": d(lv=-31, eq=[H(250)], w=1.2, hl=-14, au={"花火": -1}), "vch": d(lv=-15.5, eq=[H(200), ("pk", 420, -2, 1), ("pk", 3000, 1.5, .9)], comp=(-2, 3, 4, 60), w=1.0, duck=1, pl=-19, hl=-23, au={"港": -5}), "_verbduck": dict(pl=3, hl=3, rm=.5)}
    if not vocal: C["mel"] = d(lv=-18)
    return C
VOX = dict(vx=VX, main="voc", duo=[("dbl1", -12.5, -.85, .2), ("dbl2", -12.5, .85, .2), ("cn0", 0, -.55, .5), ("cn1", 0, .1, .6), ("cn2", 0, .6, .5)], hold=2.0, bright=0, air=-15.5, back=[("voc2", 8, .75)], target={"*": 2.6, "す": 5, "港": 3.2, "十": 2.8, "花火": 2.6}, plate={"*": -19, "港": -20}, hall={"*": -25, "港": -27, "花火": -24})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
songrun.main(globals())
