#!/usr/bin/env python3
# U18-01「ヘリウム」（仮）— 重音テト（キュート）。142・ニ長調を芯に、くしゃみのたびに半音ずつ上がる
# 2026-12-30 07:15 人間「ちょっとボカロ曲を作りましょう。夜明けの窓口、眠れない辞書、ブルースプリント、はなまる係、濡れた導火線を参考にしましょう」→ 07:19「音は新しい音も使って欲しい」
# ひと言: 言えない「すき」が体の中でふくらんで、くしゃみのたびに10センチ浮いてしまう女の子の歌
# 参考の5曲から: 窓口＝16分で跳ぶ音・曲1の弾き方・低く話すAメロ／辞書＝左右の澄んだギター・辞書のドラム・付点の食い（おもりの「辞書を三冊」）／ブルー・スプリント＝走る生のバンド・この曲だけの小さな音／はなまる係＝2つの音で跳ねるサビ・言葉と同時に鳴る音／ぬれた導火線＝半分の速さのヒップホップ・最後の言葉のしかけ
# この曲だけの決まり:
#   ① くしゃみ1回＝半音（10センチ）。曲の高さが上がるのは、くしゃみの時だけ。「すきだよ」で、一気にもどる
#   ② 歌の句の終わりは、いつも上へ跳ぶ（浮く）。「すきだよ」のあとのサビで、はじめて下へ着地する
#   ③ サビ1の和音は、4番めの音を半音上げた「浮いた」和音（Ⅱ/Ⅰ）で、主和音に帰らない。着地のサビで、はじめて帰る
#   ④ 雲の上では、低い音がぜんぶ消える（重さがない）
#   ⑤ 終わりは、「きみ」がくしゃみをする
# 使い方: python3 u18_01_helium.py sing [voc・dbl1・dbl2・voc2・kv・vch] | fx | render [パート…] | mix 出力.flac [bgm] | scenes 曲.flac | loo 場面 | clash。PART=6 で、はじめの6場面だけ
from pk_lib import *
import u18_sounds as U
TITLE = "ヘリウム（仮）"; BPM = 142; PART = int(os.environ.get("PART", 0))
SC = [("はくしゅん", 4), ("ふわり", 8), ("図書室", 16), ("がまん", 8), ("サビ1", 16), ("十センチ", 4)]
if PART: SC = SC[:PART]
KIND = {"はくしゅん": "intro", "ふわり": "solo", "図書室": "verse", "がまん": "pre", "サビ1": "chorus", "十センチ": "solo"}
k = Kit(BPM, SC, KIND, "/tmp/song181" + (f"p{PART}" if PART else ""), seed=1801, sw16=.02, tail=4.0); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z; nm = songvoc.nm; ON = lambda n: n in AT
for n, p in dict(nk="naked", ek=20, ck=120, bs=22, sub=36, oj=91, bl=83, pop=115, pi=73, pf=62, gl="strumL", gr=42, gp=42, ht=119, cho=86, pad=84, ag=101, mel=88).items(): s.use(n, p, **(dict(opt=dict(echo=0)) if n == "oj" else {}))
CHD = {"はくしゅん": "C#add9|F#maj9|G#7sus4|G#7sus4", "ふわり": "Dmaj9|E/D|C#m7|F#m9|Gmaj9|Gm6|F#m7 B7b9|Em9 A7sus4",
       "図書室": "Bm9|Bm9|Gmaj9|Gmaj9|D/F#|D/F#|Em9|A7sus4|Bm9|Bm9|Gmaj9|G#m7b5|D/A|Bm9|E9|E9", "がまん": "Gmaj9|A/G|F#m7|B7b9|Em9|Gm6|Gmaj7 A6|Bb6 C6",
       "サビ1": "Ebmaj9|F/Eb|Dm7|Gm9|Abmaj9|Abm6|Gm7 C7b9|Fm9 Bb7sus4|Ebmaj9|F/Eb|Dm7|Gm9|Abmaj9|Abm6|Bmaj7|Db6", "十センチ": "Ebmaj9|F/Eb|Ebmaj9|F/Eb"}
k.chords({n: c for n, c in CHD.items() if ON(n)})
# ============ 歌（助詞の は・へ は わ・え。「っ」は休み。句の終わりは、上へ跳ぶ） ============
R8 = lambda n: " | ".join(["r4"] * n); HOOK = "Eb4ふ.5 Bb4わ.25 Bb4り1.25 F4ふ.5 C5わ.25 C5り1.25 | A4ど.5 A4お.25 C5し.5 A4よ.25 F5お2 r.5"
SING = {
    "はくしゅん": "r3 G#4は.25 r.75 | r2.5 A#4は.25 r1.25 | r1 C#5は.25 r.75 D#5は.25 r1.75 | r2.5 F#4く.25 D5しゅ.25 D5ん1",
    "ふわり": R8(8),
    "図書室": "r.5 F#4し.25 F#4ず.25 F#4か.5 A4に.5 r.5 F#4し.25 F#4な.25 F#4く.5 E4ちゃ.5 | D4い.75 F#4け.25 F#4な.5 F#4い.5 A4の.5 D5に1 r.5 | B4と.25 B4な.25 B4り.5 A4の.5 r.25 F#4せ.25 F#4き.5 A4に.5 r.5 B4き.25 B4み.25 | C#5が.25 r.25 B4き.5 E5た1.5 r1.5 | "
        "r.25 A4ぺ.5 A4え.25 B4じ.5 A4を.5 A4め.5 B4く.25 A4る.5 r.25 F#4ふ.25 F#4り.25 | A4を.5 E4し.5 A4て1.25 r1.75 | r.75 A4は.25 A4な.25 F#4の.5 r.25 F#4お.25 A4く.25 D5が.5 B4む.5 A4ず.5 | B4む.5 A4ず.5 C#5す.5 E5る1 r1.5 | "
        "F#4い.25 F#4ち.25 F#4ば.25 F#4ん.5 r.25 B4う.25 B4え.25 A4の.5 A4た.5 C#5な.5 B4の.5 | D5ほ.5 D5ん.5 F#5に1.25 r1.75 | B4きょ.5 B4お.25 G4わ.5 r.25 F#4な.25 A4ぜ.25 B4か.5 r.5 B4て.5 B4が.5 | D5と.5 B4ど.5 F#5く1.5 r1.5 | "
        "r.25 A4う.5 A4わ.25 A4ば.25 A4き.25 F#4の.5 r.25 A4う.25 B4ら.25 D5が.75 B4す.5 | A4う.5 B4す.5 A4う.5 C#5す.5 F#5る1.25 r.75 | G#4え.5 r1 B4う.25 B4そ.5 r1 G#4じゅ.75 | G#4せ.5 G#4ん.5 G#4ち.5 B4う.25 B4い.25 B4て.5 E5る.75 r.75",
    "がまん": "B4ば.5 B4れ.25 B4な.25 B4い.25 A4よ.25 A4お.25 B4に.5 r.25 D5つ.25 D5ま.25 C#5さ.5 B4き.5 | r.25 C#5の.5 C#5ば.5 E5す1.5 r1.25 | r.5 A4き.25 A4み.25 C#5が.5 r.25 C#5し.25 C#5ん.25 C#5ぱ.25 B4い.5 A4そ.25 A4お.25 C#5に.5 | D#5み.75 r.25 F#5て1.5 r1.5 | "
        "r.5 B4か.25 B4ぜ.5 r.25 D5ひ.5 D5い.25 E5た1 r.75 | r.5 Bb4お.25 D5だ.5 D5い.25 Bb4じ.5 E5に1.5 r.5 | D5だ.5 E5め.5 r.25 B4や.25 B4さ.25 B4し.25 C#5く.5 C#5さ.25 C#5れ.25 C#5た.25 E5ら.75 | D5は.25 r.5 F5は.25 r.5 G5は.25 r.75 Bb4く.25 Eb5しゅ.25 Eb5ん1",
    "サビ1": HOOK + " | C5か.25 C5か.5 D5と.25 C5が.5 r.25 A4ゆ.25 A4か.5 C5に.5 r.25 F4と.25 F4ど.5 | G4か.25 Bb4な.5 F5い1.75 r1.5 | r.25 Eb5や.5 Eb5さ.25 Eb5し.25 C5い.5 r.25 C5こ.5 C5え.25 Bb4が.5 G4す.25 Bb4る.5 | B4た.5 B4び.25 F5に2 r1.25 | "
        "D5か.25 D5ら.25 D5だ.5 Bb4の.25 r.25 D5な.5 E5か.5 Db5が.5 r.25 C5か.25 C5る.5 | C5く.5 C5な.5 G5る2 r1 | " + HOOK + " | C5き.25 C5み.25 C5の.5 r.25 D5つ.25 D5む.25 C5じ.25 A4が.5 r.25 A4み.25 C5え.5 C5ちゃ.25 r.25 | F5た2 r2 | "
        "r.5 Bb4お.25 Eb5だ.5 Eb5い.25 C5じ.5 F5に.75 r.25 Eb5て.5 Eb5い.25 Eb5う.25 | Eb5く.25 Eb5ら.25 B4い.5 Eb5な.5 F5ら1 r1.5 | Bb4だ.5 Bb4い.25 Eb5じ.25 F#5に.5 r.25 F#5し.5 Eb5て.25 Eb5よ.5 r.25 Bb4わ.25 Eb5た.5 | F5し.25 F5の.25 r.25 Db5こ.5 Ab5と2.25 r.5",
    "十センチ": R8(4)}
NOTES = k.sung({n: t for n, t in SING.items() if ON(n)}); k.lead(NOTES)
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "notes": print(len(NOTES)); sys.exit()
# ============ 道具 ============
RG = np.random.default_rng(1801)
def ch(st, b, pat, v, lo=57, hi=76, n=4, gate=.88, reg=None, **o): k.comp(st, b, pat, v=v, reg=reg or st, lo=lo, hi=hi, n=n, gate=gate, **o)
def dr(st, b, v=1.0, **K): s.dr(st, b, v=v, **K)
def bass(b, pat, v=98, st="bs", lo=None, gate=.94): k.bl(st, b, pat, v, gate=gate, lo=lo)
def sub(b, pat="r---------------", v=86): k.bl("sub", b, pat, v, gate=.98, lo=26)
gL, gR, gP = s.gtr("gl", 31), s.gtr("gr", 32), s.gtr("gp", 33)
def pick(b, form, v=84, pos=None, L=1.6):      # 1音ずつ（ギター）。form: "0:6 3:3 4:2 …"＝16分の番号:下から何本目の音
    q = k.cs(b); I = [(float(a), int(c)) for a, c in (x.split(":") for x in form.split())]
    for i, (a, c) in enumerate(I):
        F = gP.fr(k.shape(q[min(len(q) - 1, int(a * len(q) / 16))], pos)); K = sorted(F, reverse=True); st = K[min(c, len(K) - 1)]; gP.note(b * 4 + a / 4, min(L, 4 - a / 4 + .3), st, F[st], v + (8 if a == 0 else 0) - (5 if a % 2 else 0))
S1K = {"D": ["D", "E", "F#", "G", "A", "B", "C#"], "Eb": ["Eb", "F", "G", "Ab", "Bb", "C", "D"]}
Q7 = lambda c: re.sub(r"(maj9|m9|9sus4|7b9|13|69|6|m7b5)(?=$|/| )", lambda m: {"maj9": "maj7", "m9": "m7", "9sus4": "7sus4", "7b9": "7", "13": "7", "69": "add9", "6": "add9", "m7b5": "m7b5"}[m[1]], c).replace("madd9", "m")
def me(st, b, src, v, lo=60, hi=86, key="D"):      # 旭さんの曲1の右手の弾き方（16分で大きく跳ぶ）を、この曲の和音に写す
    s.s1(st, b, src, [" ".join(Q7(x) for x in k.cs(b))], {(PC[n[0]] + (1 if "#" in n else -1 if "b" in n[1:] else 0)) % 12 for n in S1K[key]}, "R", v, 0, lo, hi)
CU = {"lib": [], "kus": [], "wm": [], "tap": [], "fw": []}      # 新しく作った音（u18_sounds.py）を置く表
def wm(b, beat, L, v=1.0, rise=1.0, lo=58, hi=76, n=4): CU["wm"].append((b * 4 + beat, L, tuple(k.voice(k.at(b * 4 + beat), "wm", lo, hi, n)), v, rise))
def fw(b, spec, v=1.0):      # 「ふわ」と鳴るリード。spec は旋律と同じ書き方。前の音から4半音以上上がる時と、句の頭は、下からすべって入る
    q = b * 4.0; last = None
    for w in spec.split():
        n, d = w.split(":"); d = float(d)
        if n != "r": m = n2m(n); CU["fw"].append((q, d, m, v * (1 if d > .3 else .8), -2.0 if last is None or m - last >= 4 else 0.0)); last = m
        else: last = None
        q += d
# ============ 1. はくしゅん（図書室。時計・ページ・えんぴつ。3回 息を吸って、しん、となって、くしゃみ） ============
b0 = AT["はくしゅん"]
for q in range(12): s.add("ck", b0 * 4 + q, .1, 36 + q % 2, 70 if q % 2 == 0 else 60)
ch("pi", b0, "O_______________", 58, 53, 71, gate=1.0); ch("pi", b0 + 1, "O_______________", 60, 53, 71, gate=1.0); ch("pi", b0 + 2, "O_____..........", 62, 53, 71)
CU["lib"] += [("page", b0 * 4 + 1.5, .55, -.45), ("pencil", b0 * 4 + 4.0, .32, .5), ("pencil", b0 * 4 + 5.25, .28, .5), ("page", b0 * 4 + 7.0, .4, -.3)]; CU["kus"].append((b0 * 4 + 14.75, 1.25, "ふわり", 1.0))
# ============ 2. ふわり（くしゃみで半音上がって、バンド全員。跳ぶシンセが、サビの「1・5・5 → 2・6・6」を先に鳴らす） ============
b0 = AT["ふわり"]
RIFF = ("D5 . A5 . A5 A4 . E5 . B5 . B5 . . F#5 A5", "G#5 . E5 . B5 . G#5 E6 . . . . B4 E5 G#5 B5", "C#5 . G#5 . G#5 G#4 . E5 . E5 . C#5 . . B4 C#5", "A5 . F#5 . C#5 . A5 E6 . . . . C#5 E5 A5 C#6",
        "D5 . B5 . B5 D5 . F#5 . A5 . A5 . . F#5 B5", "Bb5 . G5 . E5 . Bb5 D6 . . . . Bb4 D5 E5 G5", "A5 . E5 . C#5 . A5 . A5 . F#5 . D#5 . C6 .", "B5 . G5 . F#5 . D5 . E5 . . . . . . .")
KA = ("O.....x...O.....", "..x...O...O..x.."); SA = ("....O..-....O.-.", "....O..-.-..O..."); HA = ("x.x.xxx.x.x.x.x.", "x.xxx.x.x.x.x..."); BA = ("r-----r-..r-r-5-", "r--r..r-..r-r-i-")
GA = ("D..uD.u.D.uD.uDu", "D..uD.uD..uD.uDu"); GB = ("..u..u.D..u.u..u", "..u.D..u..uD..u.")
def full(b, i, v=1.0, ride=False, hats=True):
    e = i % 2; dr("nk", b, K=KA[e], S=SA[e], v=v); hats and dr("nk", b, v=v * .9, **({"RD": ("O.x.x.xxO.x.x.x.", "O.x.x.x.O.xxx.x.")[e]} if ride else {"H": HA[e], "O": "..............x." if e else "." * 16}))
for i in range(8):
    b = b0 + i; last = i == 7; s.six("oj", b, RIFF[i], 98 if i % 4 < 2 else 82, hi=n2m("A5")); full(b, i) if i not in (3, 7) else None
    if i == 3: dr("nk", b, K="O.....x...O..x..", S="....O..-..o.O.oo", H="x.xxx.x.x.x.....", T2="..............x.")
    if i == 7: dr("nk", b, K="O.....O.O.......", S="....O..-..xxo.O.", H="x.x.x.x.........", T1="........x.......", T3="............x..x")
    bass(b, BA[i % 2] if not last else "r--r..r-r-......", 100); sub(b, "r-------..r-----" if not last else "r-----r-r-......", 84); k.strum(gL, b, GA[i % 2] if not last else "D..uD.uDD.......", 88); k.strum(gR, b, GB[i % 2] if not last else "..u..u.DD.......", 76, strings=(4, 3, 2, 1), need=3)
    i in (1, 5) and wm(b, 0, 3.6, .9)
    ch("pop", b, ("O__O__O_..O_O_..", "O__O__O_..O__O__")[i % 2] if not last else "O__O__O_O_......", 86, 57, 75, gate=.7)
s.hit("nk", b0 * 4, "C1", 112); s.hit("nk", (b0 + 4) * 4, "C2", 104)
for i, x in ((2, "r:1 E5:.75 G#5:.75 B5:1.5"), (3, "r:.5 A5:.75 F#5:.25 C#6:2"), (6, "r:.5 C#5:.75 E5:.25 A5:.5 B5:.75 A5:.25 F#5:.5 D#5:.5"), (7, "G5:.75 F#5:.25 D6:1.2")): fw(b0 + i, x)      # 声の「ふわり」に、言葉のないリードが返す
# ============ 3. 図書室（4小節ごとに、役が入れかわる: 鍵盤と「しーっ」 → ギター → 浮く音 → 止まる） ============
b0 = AT["図書室"]
PIA = ("..O_..o___..O_..", "....O___..o_..o_"); L_ = lambda n, b, q, g=.5, p=0.0: CU["lib"].append((n, b * 4 + q, g, p))
for i in range(16):
    b = b0 + i; e = i % 2; q4 = i // 4
    if q4 < 3: ch("pi", b, PIA[e] if q4 != 1 else "O_____..........", (74, 68, 72)[q4], 55, 71, n=3, gate=.8); L_("shh", b, 1, .30 if q4 else .36, .12); L_("shh", b, 3, .30 if q4 else .36, .12)
    if q4 == 0: bass(b, "r-----..r-..5---" if e == 0 else "r-----..r-....i-", 78); L_("pencil", b, 2.25, .2, .55) if e else None
    if q4 == 1: bass(b, "r-----..r-..5-r-" if e == 0 else "r-----..r-r-..i-", 82); pick(b, "0:0 3:2 4:3 6:4 8:1 11:3 12:4 14:2" if e == 0 else "0:0 2:3 3:2 6:4 7:3 10:2 12:4 15:3", 82); dr("nk", b, K="o.....o.........", SS="....x.......x..-", H="x.-.x.-.x.-.x.--", v=.7)
    if q4 == 2: bass(b, "r--r..r-..r-..5-" if e == 0 else "r--r..r-..r-r-i-", 86); pick(b, "0:0 3:3 6:2 8:4 11:3 14:2" if e == 0 else "0:0 4:3 7:4 10:2 13:3", 78); dr("nk", b, K=("o.....o...o.....", "o..o......o.....")[e], SS="....x..-....x...", H="x.x-x.x.x.x-x.x-", v=.76)
L_("page", b0, 1.5, .4, -.5); L_("page", b0 + 4, 1.5, .42, -.5); L_("page", b0 + 5, 3.0, .3, .4)      # 「ページを めくる」
for i, x in ((3, "r:2.5 B5:.25 C#6:.25 E6:1"), (11, "r:2.5 D5:.25 F#5:.25 B5:.5 D6:.5")): s.mel("oj", b0 + i, x, v=78)      # 句のすきまで、上へ跳ぶ返事
wm(b0 + 11, 0, 2.2, .8); wm(b0 + 12, 0, 3.7, .55, .5); wm(b0 + 13, 0, 3.7, .55, .5)
for i in (12, 13): b = b0 + i; bass(b, "r-------..r-----", 80); dr("nk", b, K="o.........o.....", SS="........x.......", H="x...x...x...x...", v=.66)
b = b0 + 14; ch("pi", b, "O_..........O_..", 84, 55, 72); bass(b, "r-..........r-..", 92); dr("nk", b, K="O...........O...", SS="O...........O...", v=.84)      # 「え」「うそ」: 全員で1回だけ打って、だまる
for j in range(10): CU["tap"].append((b * 4 + 4 + 1.5 + j * .25, n2m("E6") + j, .34 + .02 * j, -.5 + j * .1))      # メジャーの目盛り。10こで、10センチ
ch("pi", b + 1, "O_..............", 80, 55, 72); bass(b + 1, "r-..............", 88)
# ============ 4. がまん（下から太鼓。きみの声だけの所で、しん。上っていく和音 → 3回の息 → くしゃみ） ============
b0 = AT["がまん"]
for i in range(4):
    b = b0 + i; e = i % 2; dr("nk", b, K=("O.....O...O.....", "O..O......O...O.")[e], T4=("..x..x.x..x..x..", "..x..x..x..x.x..")[e], T3=("............x.x.", ".......x......xx")[e], S="....x.......x..." if i > 1 else "." * 16, H="x...x...x...x...", v=.72 + .05 * i)
    bass(b, ("r-r-..r-r-..r-r-", "r-..r-r-..r-r-i-")[e], 88 + 3 * i); ch("pf", b, ("O__O__..O__O__..", "O__O__O_..O_O_..")[e], 74 + 4 * i, 55, 73, gate=.8); k.strum(gL, b, ("D.....u.D..u..u.", "D..u..u.D..uD.u.")[e], 76 + 4 * i); sub(b, "r-------r-------", 74 + 3 * i)
for i in (4, 5): b = b0 + i; ch("pad", b, "O_______________", 72, 55, 72, gate=1.0); sub(b, "r-----..........", 78); s.add("ht", b * 4, .5, 60, 84); s.add("ht", b * 4 + 2, .5, 60, 78)      # きみの声（和音がしゃべる）と、心臓だけ
b = b0 + 6; ch("pop", b, "O_O_O_O_O_O_O_O_", 84, 57, 76, gate=.7); bass(b, "r-r-r-r-r-r-r-r-", 96); sub(b, "r-------r-------", 84); dr("nk", b, K="O...O...O...O...", S="o.o.o.o.oooooooo", v=.86); k.strum(gL, b, "D.D.D.D.D.D.D.D.", 84, d=.5)
b = b0 + 7; [(ch("pop", b, "." * a + "O" + "_" + "." * (14 - a), 92, 57, 78, gate=.8), dr("nk", b, K="." * a + "O" + "." * (15 - a), SS="." * a + "O" + "." * (15 - a), v=.9), bass(b, "." * a + "r-" + "." * (14 - a), 96)) for a in (0, 3, 6)]      # は・は・は
CU["kus"].append((b * 4 + 2.75, 1.25, "サビ1", 1.15))
# ============ 5. サビ1（半音上がって、変ホ長調。浮いたまま、主和音に帰らない） ============
b0 = AT["サビ1"]
PC1 = ("O__O__O_..O_O_..", "O__O__O_..O__O_O"); BC = ("r-----r-..r-r-5-", "r--r..r-r-..r-i-")
for i in range(16):
    b = b0 + i; e = i % 2; two = i >= 8; last = i == 15
    if last: dr("nk", b, K="O.....O...O.....", S="....O...........", RD="O...x...........", T1="........xx......", T2="..........xx....", T4="............x.xx"); 
    elif i == 7: dr("nk", b, K="O.....x...O..x..", S="....O..-..xxO.oo", H="x.x.x.x.x.......", T3="..............x.")
    else: full(b, i, 1.0, ride=two)
    not last and dr("ek", b, S="....O.......O...", v=.72)
    bass(b, BC[e] if not last else "r-----r---------", 102); sub(b, "r-------..r-----" if not last else "r---------------", 88)
    k.strum(gL, b, GA[e] if not last else "D.....D.........", 92); two and k.strum(gR, b, GB[e] if not last else "D...............", 82, strings=(4, 3, 2, 1), need=3)
    ch("pop", b, PC1[e] if not last else "O_____O_________", 88 + 4 * two, 57, 75, gate=.7 if not last else 1.0); two and ch("cho", b, "O_______________" if len(k.cs(b)) == 1 else "O_______O_______", 74, 58, 75 if "m9" not in k.cs(b)[0] else 69, n=4 if "m9" not in k.cs(b)[0] else 3, gate=1.0)
    if not two: me("oj", b, (2, 6, 5, 23, 2, 6, 5, 23)[i], .60, 62, 86, "Eb")      # 曲1の弾き方で、歌のうしろをこまかく跳ぶ
    if i in (1, 5, 9, 13): wm(b, 0, 3.6, 1.0)
for i, x in ((1, "r:3 F5:.25 A5:.25 C6:.25 Eb6:.25"), (5, "r:3 F5:.25 Ab5:.25 B5:.25 Eb6:.25"), (9, "r:3 F5:.25 A5:.25 C6:.25 F6:.25"), (11, "r:2.25 D5:.25 F5:.25 G5:.25 Bb5:.25 D6:.75"), (15, "r:1 F5:.25 Ab5:.25 Bb5:.25 Db6:.25 F6:.25 Ab6:1.75")): s.mel("oj" if i > 7 else "bl", b0 + i, x, v=80)
for i, c in ((0, "C1"), (4, "C2"), (8, "C1"), (12, "C2")): s.hit("nk", (b0 + i) * 4, c, 110 if i in (0, 8) else 98)
for i, x in ((3, "r:2.5 F5:.5 Bb5:1"), (5, "r:2.75 F5:.25 B5:1"), (13, "r:2.5 Ab5:.5 B5:1")): fw(b0 + i, x, .9)      # 歌のすきま
# ============ 6. 十センチ（跳ぶシンセだけになって、目盛りが鳴る） ============
if ON("十センチ"):
    b0 = AT["十センチ"]; UP = lambda x: " ".join(q if q == "." else nm(n2m(q) + 1) for q in x.split())
    for i in range(4):
        b = b0 + i; s.six("oj", b, UP(RIFF[i % 2]), 92 - 3 * i, hi=n2m("Bb5")); sub(b, "r-----r-..r-----", 84); dr("ek", b, K="O.....x...O.....", S="........O.......", H="x.x.x.xxx.x.x.x.", v=.8); i % 2 and wm(b, 0, 3.6, .8); ch("pi", b, PIA[i % 2], 74, 56, 73, n=3, gate=.8); fw(b, ("Eb5:.5 Bb5:.25 Bb5:1.25 F5:.5 C6:.25 C6:1.25", "A5:.5 G5:.25 F5:.5 C5:.25 F5:1.5 r:1", "Eb5:.5 Bb5:.25 Bb5:1.25 F5:.5 C6:.25 C6:1.25", "C6:.5 A5:.25 F5:.5 A5:.25 Eb6:2.5")[i])
# ============ 新しい音（u18_sounds.py）をステムにする ============
def custom(only=()):
    N = int(s.dur * SR); W = lambda n: not only or n in only; sv = lambda n, o: sf.write(s.path(n), (o * (.9 / max(1e-6, float(np.abs(o).max())))).astype(np.float32), SR, subtype="PCM_24"); T_ = lambda q: s.sec(q)
    if W("lib"):
        o = np.zeros((N, 2), np.float32)
        for j, (n, q, g, p) in enumerate(CU["lib"]): U.put(o, T_(q) - (.19 if n == "page" else .03 if n == "shh" else 0), dict(page=lambda: U.page(j), shh=lambda: U.shh(.27, j), pencil=lambda: U.pencil(4 + j % 3, seed=j), thud=lambda: U.thud(j))[n](), g, p)
        sv("lib", o)
    if W("kus"):
        o = np.zeros((N, 2), np.float32)
        for j, (q, L, n, g) in enumerate(CU["kus"]): c = k.voice(k.ch(AT[n]), "kus", 60, 80, 5); U.put(o, T_(q) - .16, U.sneeze(c, L * s.b, 1.0, 1.0, j + 1), g)
        sv("kus", o)
    if W("wm"):
        o = np.zeros((N, 2), np.float32)
        for j, (q, L, c, v, rs) in enumerate(CU["wm"]): U.put(o, T_(q), U.floatch(c, L * s.b, rs, .11, 3800, .03, .16, j), v)
        sv("wm", o)
    if W("fw"):
        o = np.zeros((N, 2), np.float32)
        for j, (q, L, m, v, f) in enumerate(CU["fw"]): U.put(o, T_(q), U.fuwa(m, L * s.b * .97, v, frm=f, tm=.10 if L > .3 else .05, vib=.20 if L > .9 else 0, seed=j))
        sv("fw", o)
    if W("tap"):
        o = np.zeros((N, 2), np.float32)
        for j, (q, m, g, p) in enumerate(CU["tap"]): U.put(o, T_(q), U.tick(m, j), g, p)
        sv("tap", o)
    if W("kimi") and os.path.exists(s.path("kv")):      # きみの声: テトの歌の口の動きを、低い和音に写す
        m = s.load("kv"); o = np.zeros((N, 2), np.float32)
        for a, e, tr in KIMI:
            i, j = int(T_(a) * SR) - 3000, int(T_(e) * SR) + 9000; q = a; car = np.zeros((j - i, 2), np.float32)
            while q < e + .5:
                c = k.at(min(q, e - .01)); L = 1.0; v = k.voice(c, "kimi", 46, 63, 4, True); n_ = U.n_(L * s.b + .02); u = U.u_(n_); y = np.zeros((n_, 2))
                for h, p in enumerate(v): l, r_ = U._voices(p, u, tr * np.ones(n_), det=(-6, 4, 9), ph=h); y += np.stack([l, r_], 1)
                y *= (np.minimum(1, u / .012) * np.clip((n_ / SR - u) / .012, 0, 1))[:, None]; g = int(T_(q) * SR) - i; w = min(n_, len(car) - g); w > 0 and np.add(car[g:g + w], y[:w].astype(np.float32), out=car[g:g + w]); q += L
            z_ = np.stack([U.vocode(m[i:j], car[:, c_:c_ + 1]) for c_ in (0, 1)], 1); o[i:j] += z_ * (.5 / max(1e-6, np.abs(z_).max()))
        sv("kimi", o)
# ============ 調声 ============
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]; mk = ""
    if KIND[n] == "chorus":
        if L >= .95 or x["head"]: mk += "!"
        if up and x["midi"] >= x["prev"] + 4 and L >= .9: mk += "/"
        return mk + ("~" if L >= 1.4 else "")
    if n in ("はくしゅん",): return "!" if x["midi"] >= 74 else "?"
    return ("?" if L <= .3 and not x["head"] else "") + ("/" if up and x["midi"] >= x["prev"] + 4 and L >= .9 else "") + ("~" if L >= 1.4 else "")
VX = k.vox(); VX.N["voc"] = NOTES; PCS = lambda b, d=0: [x for x in pcs(k.at(b)) if not (k.at(b).split("/")[0].endswith(("maj7", "maj9")) and x == split_(k.at(b))[0] and d >= .45)] or pcs(k.at(b))
CN = [e for e in NOTES if KIND[k.where(e[0])[0]] == "chorus"]; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN
VX.N["voc2"] = sorted(sum((VX.under(NOTES, PCS, (AT[n] + a) * 4 - .1, (AT[n] + z_) * 4) for n in ("サビ1",) if ON(n) for a, z_ in ((0, 2), (6, 10), (12, 16))), []))
b0 = AT["がまん"]; KV = [e for e in NOTES if (b0 + 4) * 4 <= e[0] < (b0 + 6) * 4]; VX.N["kv"] = [(b, d, p - 5, w) for b, d, p, w in KV]; KIMI = [((b0 + 4) * 4 + .4, (b0 + 5) * 4 - .5, -12), ((b0 + 5) * 4 + .4, (b0 + 6) * 4 - .3, -12)]
VCH = []
if ON("ふわり"):
    b0 = AT["ふわり"]
    for i, (P_, y) in enumerate((("D5 A5 A5", "ふ わ り"), ("E5 B5 B5", "ふ わ り"))):
        for r_ in (0, 4): VCH += [((b0 + r_) * 4 + i * 2 + q, d, n2m(p), w) for q, d, p, w in zip((0, .5, .75), (.45, .22, .9), P_.split(), y.split())]
VO = "cute"
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({n: v for n, v in {"はくしゅん": (-.1, .3), "図書室": (-.30, -.16), "がまん": (-.12, .24), "サビ1": (.26, .36)}.items() if ON(n)}); CL = dict(sCons=1.6, zCons=1.0, consMain=1, burst=1.1, rCons=.9)
    if W("voc"): VX.sing("voc", NOTES, VO, tune, {"intro": 0, "verse": 7, "pre": 9, "chorus": 12}, DY, more=dict(human=.18, hCons=1.8) | CL)
    if W("dbl1"): VX.sing("dbl1", CN, VO, tune, {"chorus": 9}, [], human=.4, more=SV_(.2, .985) | CL)
    if W("dbl2"): VX.sing("dbl2", CN, VO, tune, {"chorus": 9}, [], human=.4, more=SV_(.2, 1.02) | CL)
    if W("voc2") and VX.N["voc2"]: VX.sing("voc2", VX.N["voc2"], VO, lambda x: "", {"chorus": 8}, [], human=.3, more=SV_(.45, .97) | CL)
    if W("kv"): VX.sing("kv", VX.N["kv"], VO, lambda x: "!", {"pre": 0}, [], human=.1, more=dict(hCons=1.8) | CL)
    if W("vch") and VCH: VX.chops("vch", VCH, gate=.8, voice=VO, tune=lambda x: "", vib={"solo": 0}, dyn=[], human=.1, more=dict(hCons=1.8) | CL)
s.use("vch", 87); s.ev["vch"] = []
k.melodize(NOTES)
# ============ 混ぜる ============
LOUD = {"はくしゅん": -19, "ふわり": -11.6, "図書室": -15.6, "がまん": -13.4, "サビ1": -11, "十センチ": -13}
KTGT = [-4, 0, -2, -3, -3.4, -4.4, -6.2, -8.6, -13]; TOP = 0.0; MONO = 130; KICKS = ("nk", "ek"); BASSES = ("bs", "sub"); LEADS = {"*": ["oj"]}; SKIP = ("mel", "vch"); FADE = 1.6; RAMP = .02; LUFS = -13.5; DESC = "仮（重音テト。くしゃみのたびに半音ずつ浮いていく歌）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    C = {"nk": d(lv=-19.5, tr=(2, 0), peak=17, rm=-27, pl=-27, hl=-34), "ek": d(lv=-25, tr=(2, 0), rm=-27, pl=-22, au={"十センチ": 4}), "ck": d(lv=-32, eq=[H(300)], rm=-18, pl=-22, pan=-.35), "bs": d(lv=-19.5, eq=[H(45), ("pk", 800, -2.5, .8), ("pk", 2600, -3, .9), ("lpf", 5600)], comp=(-3, 3, 8, 90), w=.6, lo=150, duck=1.5), "sub": d(lv=-22.5, eq=[H(25), ("lpf", 700)], duck=2),
        "oj": d(lv=-19, eq=[H(260), ("pk", 3400, -1.5, 1), ("hs", 9000, -2)], w=1.0, pan=-.08, duck=.8, pl=-17, hl=-20, au={"サビ1": -5, "図書室": -3}, **vk(2500, 4)), "bl": d(lv=-25, eq=[H(400), ("hs", 9000, -2)], w=1.1, pl=-15, hl=-16), "pop": d(lv=-21.5, eq=[H(210), ("pk", 420, -1.5, 1), ("hs", 7500, -2)], w=1.12, duck=2, pl=-20, hl=-24, **vk(2400, 4)),
        "pi": d(lv=-21, eq=[H(130), ("pk", 330, -1.5, 1), ("hs", 6500, 1.5)], w=.9, pan=.14, rm=-22, pl=-18, hl=-24, au={"十センチ": -3}, **vk(2200, 3)), "pf": d(lv=-22.5, eq=[H(90), ("pk", 300, -2, 1)], w=1.0, duck=1, rm=-23, pl=-20, hl=-24, **vk(2100, 3)), "gl": d(lv=-22, eq=[H(140), ("pk", 420, -1.5, 1)], pan=-.62, rm=-22, pl=-24, **vk(2500, 3)), "gr": d(lv=-24, eq=[H(220), ("hs", 7000, 1)], pan=.62, rm=-22, pl=-24, **vk(2500, 3)),
        "gp": d(lv=-22, eq=[H(130), ("pk", 350, -1.5, 1)], pan=-.42, rm=-21, pl=-18, hl=-25, **vk(2300, 2)), "ht": d(lv=-22, eq=[H(35)], w=.4), "cho": d(lv=-25, eq=[H(220), ("pk", 400, -2, 1)], w=1.2, pl=-19, hl=-21, **vk(2000, 3)), "pad": d(lv=-27, eq=[H(180), ("pk", 350, -2, 1)], w=1.2, pl=-20, hl=-22), "vch": d(lv=-21, eq=[H(260), ("pk", 420, -2, 1), ("hs", 7000, 2)], comp=(-2, 3, 4, 60), pan=.3, pl=-16, hl=-20),
        "lib": d(lv=-26, eq=[H(250), ("hs", 9000, -2)], rm=-20, pl=-24, peak=16), "kus": d(lv=-15.5, eq=[H(40)], w=1.1, pl=-14, hl=-15), "wm": d(lv=-21, eq=[H(190), ("pk", 400, -1.5, 1)], w=1.2, duck=1, pl=-16, hl=-17, au={"図書室": -2}, **vk(2300, 4)), "fw": d(lv=-19, eq=[H(260), ("pk", 1300, -1.5, 1), ("hs", 8000, 1.5)], comp=(-3, 3, 6, 80), w=.9, pan=.12, pl=-15, hl=-18, au={"サビ1": -4, "十センチ": 1}, **vk(2600, 3)), "tap": d(lv=-25, rm=-18, pl=-18, peak=16), "kimi": d(lv=-19, eq=[H(120), ("pk", 2600, 2, .9)], w=1.0, pl=-18, hl=-20), "_verbduck": dict(pl=2, hl=2, rm=.5)}
    if not vocal: C["mel"] = d(lv=-18)
    return C
VOX = dict(vx=VX, main="voc", duo=[("dbl1", -10, -.85, .2), ("dbl2", -10, .85, .2)], hold=2.0, bright=0, air=-15.5, back=[("voc2", 7.5, .75)], target={"*": 1.8, "はくしゅん": 6, "図書室": 2.8, "がまん": 2.2, "サビ1": 2.4}, plate={"*": -18, "はくしゅん": -14, "図書室": -19}, hall={"*": -24, "はくしゅん": -18})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "fx": custom(sys.argv[2:]); sys.exit()
songrun.main(globals())
