#!/usr/bin/env python3
# U17-79「スキャンダル」（仮）— 重音テト（クリア）の、今のガラージ（2ステップ）。136・嬰ヘ短調
# 2026-12-29 0:12〜0:20 「もうちょい現代的な音楽にならない？」「曲名ひどすぎる」「題材も酷すぎる」→ 題材と曲名を5つ出して「良い」「全部」。その1曲め
# 物語: 世界中が知っているきみと、知られてはいけないわたし。裏口から、少しおくれて、知らないふたりのふりで出る。タクシーの中、コートの下で、からまった指が、言うことを聞かない。窓の外で、カメラがひとつ。
#   言いわけなら百個あるのに、使わない。撮りたいなら、撮ればいい。きみを好きなわたしの顔が、いちばんきれいだから。
#   （後半）白いテーブルと、ならんだマイク。紙には「ただの友だち」と書いてある。読むだけで守れるのに、くちびるが言うことを聞かない。——「好きです」
# この曲だけのもの:
#   ① カメラのシャッターが、リズムになる（はじまりは、シャッターと、切った声だけ）
#   ② 「カメラが ひとつ」の所で、全部の音が、フラッシュのように消える
#   ③ タクシーの中では、伴奏が、ドアを閉めたように、こもる（全体の高い音を閉じる）
#   ④ サビの決めの1行（きみを好きな わたしの顔が いちばん きれいだから）だけ、太鼓が半分の速さになる。「いちばん」は全員で4つ打って消えて、「きれいだから」は声だけ
#   ⑤ サビのあとは、ジャージークラブ（1小節に5つのキック）。切った声「ねえ 見て」が、主役になる
# 使わないもの: 歪んだギターの壁・生のバンドの太鼓・クラップ・上がっていく効果音・ジャズ・まるいプラック（ポコポコ）・オーケストラの楽器。題名の言葉は、歌詞に出さない
from pk_lib import *
import modern
TITLE = "スキャンダル（仮）"; BPM = 136
SC = [("カシャ", 4), ("見つかった", 8), ("裏口", 8), ("コートの下", 8), ("フラッシュ", 8), ("撮ればいい", 16), ("見せつけて", 8)]
KIND = {"カシャ": "intro", "見つかった": "solo", "裏口": "verse", "コートの下": "verse", "フラッシュ": "pre", "撮ればいい": "chorus", "見せつけて": "solo"}
k = Kit(BPM, SC, KIND, "/tmp/song79", seed=179, sw16=.09, tail=3.0); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z; nm = songvoc.nm
for n, p in dict(kg="garage2", kc="club", kh=18, sub=36, wb="warp", b8=37, st=95, pc=115, ss=79, fc=80, oj=91, ep=74, pad=84, dp=85, gl=81, hy=98, mel=88).items(): s.use(n, p, **(dict(opt=dict(pump=0, close=1)) if n == "ss" else dict(opt=dict(pump=0)) if n == "fc" else dict(opt=dict(echo=0)) if n in ("st", "pc", "gl") else {}))
s.use("sh", "shutter", fo=dict(seed=7))
HKC = "F#m9|Em9 A13|Dmaj9|G#m7b5 C#7b13"
k.chords({"カシャ": HKC, "見つかった": HKC + "|" + HKC, "裏口": "F#m9|F#m9|Dmaj9|Dmaj9|F#m9|F#m9|Dmaj9|C#7#9", "コートの下": "Bm9|C#m7|Dmaj9|A/C#|Bm9|C#m7|Cmaj9|C#7sus4 C#7",
          "フラッシュ": "Dmaj9|E6|F#m9|A/C#|Dmaj9|E6|G#m7b5|C#7sus4", "撮ればいい": "Dmaj9|C#m7|F#m9|Em9 A13|Dmaj9|E6|C#m7|F#m9|Bm9|E9sus4|C#m7|Cmaj9|Bm9|A/C#|Dmaj9 E6|F#m9", "見せつけて": HKC + "|" + HKC})
# ============ 歌 ============
R8 = lambda n: " | ".join(["r4"] * n)
SING = {      # 1秒に2音くらい・句は小節をまたぐ・入る位置は小節の前（ほめられた曲の歌と同じ割合）
    "カシャ": R8(4), "見つかった": R8(7) + " | r3 A4う.5 C#5ら.5",
    "裏口": "C#5ぐ.5 C#5ち1 B4か.5 A4ら1.5 r.5 | r1 A4す.5 C#5こ.5 C#5し.5 B4お.5 A4く.5 B4れ.5 | C#5て2.5 r1.5 | r2.5 A4し.5 C#5ら.5 C#5な.5 | C#5い1 C#5ふ.5 E5た.5 E5り.5 D5の1 r.5 | r.5 A4ふ.5 C#5り1 B4で1 A4で.5 B4よ.5 | C#5お2.5 r1.5 | r3 C#5こ1",
    "コートの下": "D5と1 C#5の.5 B4し.5 D5た1 C#5で1 | ~.5 r1 C#5か.5 E5ら.5 E5ま.5 r.25 D5た.75 | C#5ゆ.5 E5び1.5 C#5が2 | ~.5 r2.5 B4ゆ.5 D5う.5 | D5こ.5 D5と.5 C#5お2 r1 | r.5 C#5き.5 E5か1 E5な.5 B4い1.5 | ~2.5 r1.5 | r3 B4ま.5 G#4ど.5",
    "フラッシュ": "A4の.5 C#5そ.5 B4と1 A4で2 | r1 B4か.5 E5め.5 E5ら1 C#5が1 | C#5ひ.5 E5と1 C#5つ1.5 r1 | r3 C#5い.5 E5い.5 | E5わ.5 E5け1 D5な.5 C#5ら1.5 r.5 | r.5 F#5ひゃ.5 r.25 E5こ.75 E5あ.5 C#5る.5 B4の1 | D5に2.5 r1.5 | r3 C#5と.5 E5り.5",
    "撮ればいい": "F#5た1.5 E5い.5 C#5な.5 B4ら1 C#5と.5 | E5れ1 B4ば.5 C#5い1 E5い.5 r.5 C#5と.5 | F#5れ1 E5ば.5 G#5い1 F#5い1.5 | ~1.5 r1.5 C#5こ.5 E5の.5 | F#5て1.5 E5だ.5 C#5け.5 B4わ1 C#5は.5 | E5な1 G#5さ.5 F#5な1 E5い.5 r.5 E5は.5 | G#5な1 G#5さ.5 E5な1 C#5い1.5 | ~1 r1.5 B4き.5 C#5み.5 D5お.5 | "
              "F#5す.5 F#5き2.5 D5な1 | r.5 B4わ.5 D5た.5 F#5し1 E5の1 E5か.5 | G#5お1.5 E5が2.5 | ~1.5 r1.5 D5い.5 E5ち.5 | F#5ば2 E5ん1 r1 | r.5 E5き1 C#5れ.5 C#5い1 B4だ.5 A4か.5 | C#5ら4 | ~2 r2",
    "見せつけて": R8(8)}
NOTES = k.sung(SING); k.lead(NOTES)
HOOK = "F#5ね.5 r.25 E5え.25 F#5み.5 r.5 C#5て.25 E5え.5 r.25 C#5え.5 B4え.5 | r.5 A4み.25 B4て.25 C#5よ.75 r.25 E5み.5 C#5て.25 r.25 B4よ.5 r.5 | F#5ね.5 r.25 E5え.25 F#5み.5 r.5 G#5て.25 F#5え.5 r.25 E5え.5 C#5え.5 | r.5 B4み.25 C#5て.25 D5よ1 r2"
def cells(t):
    o = []; q = 0.0
    for w in t.replace("|", " ").split():
        if w[0] == "r": q += float(w[1:]); continue
        m = re.match(r"([A-G][#b]?\d)([ぁ-ゖー]+)([\d.]+)$", w); o.append((q, float(m[3]), n2m(m[1]), m[2])); q += float(m[3])
    return o
HK = cells(HOOK); assert abs(max(q + d for q, d, *_ in HK) - 14) < 1e-6
VCH = []; VC2 = []
def say(b, txt, L=VCH):
    """切った声の返事（1小節の中の、短い言葉）"""
    q = 0.0
    for w in txt.split():
        if w[0] == "r": q += float(w[1:]); continue
        m = re.match(r"([A-G][#b]?\d)([ぁ-ゖー]+)([\d.]+)$", w); L.append((b * 4 + q, float(m[3]), n2m(m[1]), m[2])); q += float(m[3])
def hook(b, bars=(0, 1, 2, 3), tr=0, L=VCH): [L.append((b * 4 + q, d, p + tr, w)) for q, d, p, w in HK if int(q // 4) in bars]
# ============ 道具 ============
RG = np.random.default_rng(179)
def ch(st, b, pat, v, lo=54, hi=72, n=4, gate=.88, reg=None, **o): k.comp(st, b, pat, v=v, reg=reg or st, lo=lo, hi=hi, n=n, gate=gate, **o)
def dr(st, b, v=1.0, **K): s.dr(st, b, v=v, hum=.0025, **K)
def bass(st, b, pat, v=100, lo=None, gate=.92): k.bl(st, b, pat, v, gate=gate, lo=lo)
def shut(b, pat, v=100, p=60):
    """シャッターを、16分の型で。O 強く・x ふつう・- 弱く・s 連写"""
    for i, c in enumerate(pat.replace(" ", "")):
        if c != ".": s.add("sh", b * 4 + i / 4, .2, 72 if c == "s" else p, {"O": v + 10, "x": v, "-": v - 26, "s": v - 8}[c])
# 2ステップの型（4小節で1まわり）。キックは1拍めと、3拍めのうら。はねる16分のあいだに、弱いリム
K2 = ("O.........O.....", "O..-......O..o..", "O.........O.....", "O.....o...O..-o."); S2 = ("....O.......O...", "....O..=....O...", "....O.......O..=", "....O.......O.=o")
SS2 = ("...-...x.-.....-", ".......-..-....x", "...-...x.-......", ".-.....x..-....."); H2 = ("x..-x..-x..-x.-x", "x..-x.-x.x.-x..-", "x..-x..-x..-x.-x", "x..-x.-xx..-x.xx"); O2 = "..x...x...x...x."; P2 = "-=x=-=x=-=x=-=x="
def HIT(b, pat):
    """全員で、同時に打つ"""
    ch("ss", b, pat, 106, 54, 72, gate=.5); bass("wb", b, pat.replace("O", "r"), 108, 28, gate=.6); bass("sub", b, pat.replace("O", "r"), 100, 28, gate=.8); dr("kg", b, 1.05, K=pat, S=pat)
def two(b, i, v=1.0, hats=2, kick=True, sn=True):
    q = i % 4; I = {}
    if kick: I["K"] = K2[q]
    if sn: I["S"] = S2[q]; I["SS"] = SS2[q]
    if hats >= 1: I["H"] = H2[q]
    if hats >= 2: I["O"] = O2
    if hats >= 3: I["P"] = P2
    dr("kg", b, v, **I)
W4 = ("r--..r.R..5.r...", "r--..r..r-..R.i.", "r--..r.R..5.r-R.", "r--..r..r--.r.i.")      # うねる低音の型
SB4 = ("r--..r....r-r...", "r--..r..r-....r.", "r--..r....r-r...", "r--..r..r--...i.")
def low(b, i, v=104, sub=96): bass("wb", b, W4[i % 4], v, 28); bass("sub", b, SB4[i % 4], sub, 28)
ST4 = ("..O..O....O..O..", "..O..O....O.O...", "..O..O....O..O..", "..O..O....O.....")
# ============ 1. カシャ（シャッターと、切った声だけ。3小節めから、低い音が2つ） ============
b0 = AT["カシャ"]
shut(b0, "O.....x...O..x..", 104); shut(b0 + 1, "..x...O...x.s.s.", 100); shut(b0 + 2, "O.....x...O..x..", 104, 62); shut(b0 + 3, "..x.........ssss", 104)
hook(b0); s.add("sub", (b0 + 2) * 4, 1.6, n2m("D1") + 12, 92); s.add("sub", (b0 + 2) * 4 + 2.5, 1.2, n2m("D1") + 12, 84); s.add("sub", (b0 + 3) * 4, 1.6, n2m("G#1"), 92); dr("kg", b0 + 2, .8, SS="....x.......x..."); dr("kg", b0 + 3, .8, SS="....x...........")
# ============ 2. 見つかった（2ステップと、うねる低音。切った声が主役。和音は、うら拍で短く） ============
b0 = AT["見つかった"]
for i in range(8):
    b = b0 + i; two(b, i, 1.0, 2 if i < 4 else 3); low(b, i); ch("st", b, ST4[i % 4], 90 + (i >= 4) * 4, 55, 71); hook(b0 + (i // 4) * 4, (i % 4,))
    shut(b, ("..........x.....", "............x.x.", "..........x.....", "........s.s.ssss")[i % 4], 92)
    if i >= 4: ch("pad", b, "O_______________" if len(k.cs(b)) == 1 else "O_______O_______", 62, 57, 74, gate=1.0)
s.hit("kg", b0 * 4, "C1", 96)
# ============ 3. 裏口（太鼓と低い音と声だけ。歌のすき間に、和音と、切った声が、2つだけこたえる） ============
b0 = AT["裏口"]
for i in range(8):
    b = b0 + i; q = i % 4; two(b, i, .92, 0 if i < 2 else 1); bass("sub", b, ("r----...r-r.....", "r-----....r-....", "r----...r-r.....", "r-----..r-r.r.i-")[q], 100, 28)      # 歌の下は、太鼓と、いちばん低い音だけ。歌が休む所（3・4小節め）で、うねる低音と和音がこたえる
    if q == 2: bass("wb", b, "..........r.R.r.", 96, 28); ch("st", b, "..........O..O..", 86, 55, 71)
    if q == 3: bass("wb", b, "r--..r..r-......", 98, 28); ch("st", b, "..O..O..O......." if i == 3 else "..O..O..O.O.....", 88, 55, 71); shut(b, "....x..........." if i == 3 else "....x...x.ss....", 90)
    if i >= 4: ch("ep", b, "O_____..O_......" if q < 2 else "O_____..........", 70, 54, 70, gate=.95, avoid=(69,) if i in (4, 5, 7) else ())
say(b0 + 2, "r2.5 E5み.25 F#5て.75"); say(b0 + 3, "r.5 E5み.25 C#5て.75"); say(b0 + 6, "r2.5 E5み.25 F#5て.75"); say(b0 + 7, "r.5 G#5み.25 F5て.75")
# ============ 4. コートの下（ドアが閉まる。太鼓は半分の速さ。伴奏が、車の中のように、こもる） ============
b0 = AT["コートの下"]
for i in range(8):
    b = b0 + i; dr("kh", b, .9 if i < 7 else .8, K=("O......o..O.....", "O.........O..o..", "O......o..O.....", "O..o......O.....", "O......o..O.....", "O.........O..o..", "O......o..O.....", "O...............")[i], S="........O......." if i < 7 else "................", H=("x.x.x.x.x.x.x.x.", "x.x.x.xxx.x.x.x.", "x.x.x.x.x.x.x.x.", "x.x.x.x.x.x.xxxx")[i % 4] if i < 7 else "................")
    bass("b8", b, ("r------r--r-----", "r---------r--r--", "r------r--r-----", "r--r------r-----", "r------r--r-----", "r---------r--r--", "r------r--r-----", "r-------r-------")[i], 100, 26); ch("ep", b, "O_______O_______", 82, 54, 70, gate=1.0, avoid=(74,) if i in (2, 4) else ()); ch("dp", b, "O_______________" if len(k.cs(b)) == 1 else "O_______O_______", 66, 46, 60, gate=1.0)
    if i in (3, 6, 7): s.mel("gl", b, {3: "r:1 E5:.5 F#5:.5 A5:1 r:1", 6: "r:2.5 D5:.5 E5:.5 G5:.5", 7: "F#5:2 F5:1 r:1"}[i], v=70)
say(b0 + 3, "r1 C#5み.5 E5て.5"); say(b0 + 7, "r1.5 F#5ね.5 F5え.5")
# ============ 5. フラッシュ（和音がふくらむ。「光った」で、全部が消える。言いわけの所は、声と低い音だけ） ============
b0 = AT["フラッシュ"]
for i in range(8):
    b = b0 + i
    if i < 3: dr("kg", b, .9, K="O...O...O...O...", SS="....x.......x...", H="..x...x...x...x." if i else "................"); ch("fc", b, "O_______________", 88, 54, 71, gate=1.0); bass("sub", b, "r---------------", 96, 26); ch("st", b, "................" if i < 1 else "..O...O...O...O.", 78, 55, 71)
    if i == 2: k.cut("fc", b * 4 + 3, b * 4 + 4); k.cut("sub", b * 4 + 3, b * 4 + 4); k.cut("st", b * 4 + 3, b * 4 + 4); s.ev["kg"] = [e for e in s.ev["kg"] if not b * 4 + 2.9 <= e[0] < b * 4 + 4]
    if i == 3: shut(b, "....O.......O...", 118, 57); s.add("sub", b * 4 + 3, .9, n2m("C#2"), 90)
    if i in (4, 5): bass("sub", b, "r-----..r-r-r...", 98, 28); bass("wb", b, "r-----..r-r-r...", 88, 28); dr("kg", b, .86, K="O.......O.o.o...", SS="....x.......x...")
    if i in (6, 7): ch("pc", b, "O_O_O_O_O_O_O_O_" if i == 6 else "O.O.O.O.........", 86 + (i - 6) * 8, 55, 72, gate=.75); bass("sub", b, "r---------------" if i == 6 else "r.r.r.r.........", 96, 28); dr("kg", b, .95, K="O...O...O...O..." if i == 6 else "O.O.O.O.........", S="................" if i == 6 else "....O.O.........")
shut(b0 + 7, "ssssssss........", 96)
# ============ 6. 撮ればいい（サビ。2ステップ＋広い和音＋うねる低音。5小節めから、オクターブで跳ぶシンセ） ============
b0 = AT["撮ればいい"]
CP = ("O__.O_....O_.O__", "O__.O_....O_O___", "O__.O_....O_.O__", "O__.O_..O__.O_O.", "O__.O_....O_.O__", "O__.O_....O_O___", "O__.O_....O_.O__", "O_______O_O_....")
OJ = {"Dmaj9": "F#4 F#5 A4 A5 C#5 C#6 A4 A5", "E6": "G#4 G#5 B4 B5 C#5 C#6 B4 B5", "C#m7": "G#4 G#5 B4 B5 C#5 C#6 E5 B5", "F#m9": "F#4 F#5 A4 A5 G#4 G#5 C#5 C#6", "Bm9": "F#4 F#5 B4 B5 C#5 C#6 D5 B5", "E9sus4": "E4 E5 A4 A5 B4 B5 D5 F#5", "Cmaj9": "G4 G5 B4 B5 D5 D6 E5 B5"}
for i in range(16):
    b = b0 + i; cs = k.cs(b); AV = (69,) if i == 2 else (66,) if i == 3 else (73,) if i in (0, 4) else ()
    if i < 8:
        two(b, i, 1.0, 2 if i < 4 else 3); low(b, i, 104, 96); ch("ss", b, CP[i % 8], 96, 54, 70, gate=.9, avoid=AV); ch("fc", b, "O_______________" if len(cs) == 1 else "O_______O_______", 74, 57, 74, gate=1.0, avoid=AV if i != 3 else (67,))
        if i >= 4 and cs[0] in OJ: s.six("oj", b, " ".join((OJ[cs[0]].split() * 2)), v=74, d=.2)
        i == 3 and shut(b, "......x.x.......", 94); i == 7 and shut(b, "....x.x.........", 94)
    elif i < 12:      # 「きみを好きな わたしの顔が」: 太鼓は半分の速さ。和音はのばすだけ。いちばん近い声
        dr("kg", b, 1.0, K=("O.......o.......", "O.........o.....")[i % 2] if i < 11 else "O.......o.......", S="........O......." , H="x...x...x...x..." if i < 11 else "x...x...x......."); ch("ss", b, "O_______________" if i < 11 else "O_________......", 90, 54, 72, gate=1.0); ch("fc", b, "O_______________" if i < 11 else "O_________......", 82, 57, 74, gate=1.0); ch("ep", b, "O_______O_______" if i < 11 else "O_________......", 80, 54, 70, gate=1.0); bass("sub", b, "r---------------" if i < 11 else "r---------......", 100, 28); bass("b8", b, "r-------........", 88, 28)
        if i in (9, 10): s.six("oj", b, " ".join((OJ[cs[0]].split() * 2)), v=62, d=.2)
    if i == 11: HIT(b, "............O.O.")      # 「い・ち・ば・ん」は、全員で4つ打って、消える
    elif i == 12: HIT(b, "O.......O.......")
    elif i == 13: shut(b, "..............ss", 104)      # 「きれいだから」は、声だけ
    elif i >= 14: dr("kc", b, 1.0, K="O...O...O..O..O.", S="....o.......o...", H="x.x.x.x.x.x.x.x."); bass("wb", b, ("r-..r-..r-.r-.r.", "r-..r-..r-.r-.i.")[i % 2], 100, 28); bass("sub", b, "r-..r-..r-.r-.r.", 94, 28); ch("ss", b, "..O...O...O..O..", 86, 55, 71, gate=.6, avoid=(73,)); shut(b, "..x...x...x....." if i == 14 else "..x...x.....s.s.", 92)
say(b0 + 3, "r1.5 C#5み.25 E5て.25 F#5て.5 E5え.5"); say(b0 + 7, "r1 C#5み.25 E5て.25 G#5て.5 F#5え.5"); hook(b0 + 12, (2, 3))
for q, c in ((0, "C1"), (16, "C2"), (32, "C1"), (56, "C2")): s.hit("kg", b0 * 4 + q, c, 100)
# ============ 7. 見せつけて（ジャージークラブ。切った声が主役） ============
b0 = AT["見せつけて"]
JK = ("O...O...O..O..O.", "O...O...O..O..O.", "O...O...O..O..O.", "O...O...O..O.OO.")
for i in range(8):
    b = b0 + i; dr("kc", b, 1.0, K=JK[i % 4], S="....o.......o...", H="x.x.x.x.x.x.x.x." if i < 4 else "xxx.xxx.xxx.xxx.", O="..............x." if i % 2 else "................"); hook(b0 + (i // 4) * 4, (i % 4,))
    bass("wb", b, ("r-..r-..r-.r-.r.", "r-..r-..r-.r-.i.", "r-..r-..r-.R-.r.", "r-..r-..r-.r-.i.")[i % 4], 108, 28); bass("sub", b, ("r-..r-..r-.r-.r.", "r-..r-..r-.r-.i.")[i % 2], 94, 28); ch("ss", b, "..O...O...O..O.." if i % 4 != 3 else "..O...O...O.....", 88, 55, 71, gate=.6)
    [s.add("hy", (b0 + (i // 4) * 4) * 4 + q, min(d, .4), p + 12, 70) for q, d, p, w in HK if int(q // 4) == i % 4 and i >= 4]; shut(b, ("..x...x...x.....", "..x...x.....s.s.", "..x...x...x.....", "..x...x.ssssssss")[i % 4], 96)
s.hit("kc", b0 * 4, "C1", 104); s.hit("kc", (b0 + 4) * 4, "C2", 100)
# ============ 編集（伴奏だけを、切る・こもらせる・止める） ============
BLINK = [((AT["フラッシュ"] + 2) * 4 + 3.0, 1.0), ((AT["フラッシュ"] + 7) * 4 + 2.0, .98), ((AT["撮ればいい"] + 12) * 4 + 3.0, .98)]
EDIT = [((AT["裏口"] - 1) * 4 + 2, 1, "stop"), ((AT["裏口"] + 7) * 4 + 2, 1, "stop"), (AT["コートの下"] * 4, 16, "lpf", 1100, 1700), ((AT["コートの下"] + 4) * 4, 12, "lpf", 1700, 9000), ((AT["見せつけて"] + 3) * 4 + 3, 1, "stut", .25), ((AT["見せつけて"] + 7) * 4 + 2, 1, "stut", .25), ((AT["見せつけて"] + 7) * 4 + 3, 1, "stut", .125)]
k.quiet((AT["裏口"] - 1) * 4 + 3, AT["裏口"] * 4 - .02); k.quiet((AT["裏口"] + 7) * 4 + 3, AT["コートの下"] * 4 - .02)      # 回転が止まったあとの1拍は、声だけ
VCH[:] = [e for e in VCH if not any(a * 4 + 2.4 <= e[0] < a * 4 + 4 for a in (AT["裏口"] - 1, AT["裏口"] + 7))]
# ============ 調声 ============
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]; mk = ""
    if n == "撮ればいい":
        if L >= .75 or x["head"]: mk += "!"
        if up and x["midi"] >= x["prev"] + 4 and L >= .7: mk += "/"
        return mk + ("~" if L >= 1.4 else "")
    if n == "コートの下": return ("?" if L <= .5 and not x["head"] else "") + ("~" if L >= 1 else "")
    return ("!" if x["head"] else "?" if L <= .25 else "") + ("/" if up and x["midi"] >= x["prev"] + 5 and L >= .7 else "") + ("~" if L >= 1.5 else "")
VX = k.vox(); VX.N["voc"] = NOTES; PCS = lambda b, d=0: [x for x in pcs(k.at(b)) if not (k.at(b).split("/")[0].endswith(("maj7", "maj9")) and x == split_(k.at(b))[0] and d >= .45)] or pcs(k.at(b))
CN = [e for e in NOTES if AT["撮ればいい"] * 4 - .1 <= e[0] < (AT["撮ればいい"] + 13) * 4]; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN; VX.N["voc2"] = sorted(VX.under(NOTES, PCS, (AT["撮ればいい"] + 4) * 4 - .1, (AT["撮ればいい"] + 8) * 4) + VX.under(NOTES, PCS, (AT["撮ればいい"] + 8) * 4 - .1, (AT["撮ればいい"] + 13) * 4))
VO = "clear"
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({"裏口": (-.2, -.08), "コートの下": (-.32, -.24), "フラッシュ": (-.1, .2), "撮ればいい": (.24, .32)}); CL = dict(hCons=1.9, zCons=2.0, sCons=1.3, consMain=1, burst=1.1)
    if W("voc"): VX.sing("voc", NOTES, VO, tune, {"verse": 7, "pre": 9, "chorus": 13}, DY, more=dict(human=.18) | CL)
    if W("dbl1"): VX.sing("dbl1", CN, VO, tune, {"chorus": 9}, [], human=.42, more=SV_(.2, .985) | dict(zCons=1.2))
    if W("dbl2"): VX.sing("dbl2", CN, VO, tune, {"chorus": 9}, [], human=.42, more=SV_(.2, 1.02) | dict(zCons=1.2))
    if W("voc2"): VX.sing("voc2", VX.N["voc2"], VO, lambda x: "", {"chorus": 8}, [], human=.3, more=SV_(.4, .97) | dict(zCons=1.2))
    if W("vch"): VX.chops("vch", VCH, gate=.46, voice=VO, tune=lambda x: "", vib={"intro": 0, "solo": 0, "verse": 0}, dyn=[], human=.1, more=dict(formant=1.06))
s.use("vch", 87); s.ev["vch"] = []
k.melodize(NOTES)
# ============ 混ぜる ============
LOUD = {"カシャ": -15, "見つかった": -11.6, "裏口": -13.8, "コートの下": -15.4, "フラッシュ": -13.4, "撮ればいい": -10.8, "見せつけて": -10.8}
KTGT = [-2.5, 0, -3, -4.4, -4.8, -5.2, -6.4, -8.4, -12]; TOP = 0.0; MONO = 130; KICKS = ("kg", "kc", "kh"); BASSES = ("wb", "sub", "b8"); LEADS = {"*": ["hy"]}; SKIP = ("mel", "vch", "sh"); FADE = 1.2; RAMP = .02; LUFS = -13.5; DESC = "仮（重音テトの、今のガラージ。カメラのシャッターがリズムになる）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    C = {"kg": d(lv=-16.5, tr=(2.5, -1), peak=16, rm=-27, pl=-32), "kc": d(lv=-16, tr=(2, -1), peak=15, rm=-28, pl=-32), "kh": d(lv=-19, tr=(2, -1), rm=-26, pl=-28), "sh": d(lv=-25, eq=[H(400), ("hs", 9000, -2)], peak=16, rm=-20, pl=-24, au={"カシャ": 5, "フラッシュ": 4}), "sub": d(lv=-18.5, eq=[H(25), ("lpf", 700)], duck=3), "wb": d(lv=-18.5, eq=[H(60), ("pk", 260, -2, 1), ("pk", 1200, 1.5, .8)], w=.7, lo=180, duck=3, rm=-30, **vk(2000, 2)), "b8": d(lv=-19, eq=[H(26)], duck=1.5),
        "st": d(lv=-21, eq=[H(230), ("pk", 420, -2, 1), ("hs", 8000, -1)], w=1.15, duck=2, rm=-26, pl=-19, hl=-25, **vk(2300, 3)), "pc": d(lv=-20, eq=[H(180), ("pk", 380, -2, 1), ("hs", 8000, -2)], w=1.1, duck=1.5, rm=-26, pl=-20, hl=-26, **vk(2300, 3)), "ss": d(lv=-19, eq=[H(200), ("pk", 400, -2, 1), ("hs", 8000, -3)], w=1.15, duck=3.5, rm=-28, pl=-21, hl=-26, **vk(2300, 4)), "fc": d(lv=-21, eq=[H(210), ("pk", 400, -2, 1), ("hs", 7000, -3)], w=1.2, duck=4.5, pl=-20, hl=-24, **vk(2300, 4)),
        "oj": d(lv=-24, eq=[H(350), ("hs", 9000, -2)], w=1.1, pan=.2, duck=2, pl=-18, hl=-21, **vk(2600, 3)), "ep": d(lv=-20.5, eq=[H(130), ("pk", 320, -2, 1)], w=1.05, duck=1.5, rm=-24, pl=-19, hl=-22, **vk(2100, 3)), "pad": d(lv=-25, eq=[H(220), ("pk", 380, -2, 1)], w=1.25, duck=4, pl=-19, hl=-20, **vk(2000, 3)), "dp": d(lv=-23, eq=[H(70), ("pk", 250, -2, 1)], w=1.1, duck=2, pl=-20, hl=-20), "gl": d(lv=-24, eq=[H(400), ("hs", 9000, -2)], w=1.1, pan=-.25, pl=-14, hl=-15), "hy": d(lv=-25, eq=[H(500), ("hs", 7000, -3)], w=1.1, pan=-.15, duck=2, pl=-18, hl=-21),
        "vch": d(lv=-15.5, eq=[H(220), ("pk", 420, -2, 1), ("pk", 3000, 2, .9), ("hs", 8000, 2)], comp=(-2, 3, 4, 60), w=1.0, duck=1, pl=-20, hl=-25, au={"カシャ": 1.5, "コートの下": -5}), "_verbduck": dict(pl=2.5, hl=2.5, rm=.5)}
    if not vocal: C["mel"] = d(lv=-18)
    return C
VOX = dict(vx=VX, main="voc", duo=[("dbl1", -12.5, -.85, .2), ("dbl2", -12.5, .85, .2)], hold=2.0, bright=0, air=-15.5, back=[("voc2", 8, .75)], target={"*": 2.4, "裏口": 3.4, "コートの下": 3.8, "フラッシュ": 2.8, "撮ればいい": 2.2}, plate={"*": -20, "裏口": -22, "コートの下": -19}, hall={"*": -27, "裏口": -30, "コートの下": -25, "撮ればいい": -26})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
songrun.main(globals())
