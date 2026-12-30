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
SC = [("追伸", 2), ("前奏", 8), ("放課後", 12), ("真夜中", 8), ("サビ1", 20), ("きみの名前", 5), ("間奏", 8)]
if PART: SC = SC[:PART]
KIND = {"追伸": "bridge", "前奏": "solo", "放課後": "verse", "真夜中": "pre", "サビ1": "chorus", "きみの名前": "bridge", "間奏": "solo"}
k = Kit(BPM, SC, KIND, "/tmp/song183" + (f"p{PART}" if PART else ""), seed=1803, tail=4.0); s = k.s; AT, LEN, CH, FIN, z = k.AT, k.LEN, k.CH, k.FIN, k.z; nm = songvoc.nm; ON = lambda n: n in AT
PEDAL = []
for n, p in dict(kt="naked", bs=22, sub=36, sm="strumL", cr=42, wl="wallL", wr="wallR", ol=136, oj=91, cho=86, pad=84, rh=74, mel=88).items(): s.use(n, p, **(dict(opt=dict(echo=0)) if n == "oj" else {}))
s.use("pn", 62, ped=PEDAL); s.use("ps", 62, rc=dict(keep=1.0, bright=3.0))
CC = "Eadd9|Gmaj7|Cmaj7|Dadd9|C#m9|G#m7|Amaj9|B7sus4|Emaj7|C#7|F#m9|B7sus4|Amaj9|Am6|G#m7|C#7|F#m9|G#m7|Amaj7#11|Amaj7#11"
CHD = {"追伸": "Eadd9|B7sus4", "前奏": "Amaj7#11|Amaj7#11|G#m7|C#m9|Amaj7#11|Amaj7#11|F#m9 G#m7|B7sus4",
       "放課後": "Amaj9|C#m7|Amaj9|C#m7|F#m9|G#m7|Amaj9|C#m7|F#m9|G#m7|Amaj9|B7sus4", "真夜中": "F#m9|F#m9|G#m7|G#m7|Amaj9|A#m7b5|B7sus4|B7", "サビ1": CC, "きみの名前": "C#m9|G#m7|Amaj9|B7sus4|B7sus4",
       "間奏": "Amaj7#11|Amaj7#11|G#m7|C#m9|Amaj7#11|Am6|G#m7 C#m7|F#m9 B7sus4"}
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
    "間奏": R8(8)}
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
gS, gC, gW, gX, gO = (s.gtr(n, 60 + i) for i, n in enumerate(("sm", "cr", "wl", "wr", "ol")))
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
def SHU(c): r0 = split_(c)[0]; return SH(c) if "#11" not in c else k.shape(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][(r0 + 4) % 12] + "m")      # 右と、澄んだギターは、その上の短三和音（長7度のひびきを、2本のギターで作る）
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
b0 = AT["追伸"]; hhf(b0 + 1, "ラスト", 1.0); s.add("bs", b0 * 4 + 6, 1.8, n2m("B1"), 92); gO.note(b0 * 4 + 6, .9, 4, 9, 84); gO.note(b0 * 4 + 7, .9, 4, 13, 90)
# ============ 2. 前奏（5つの音。声の幽霊・オクターブのギター・ピアノ） ============
IK = ("O.....O...O.O...", "O.......O.O...o.", "O.....O...O...O.", "O...O...O.O...O."); IS = ("....O.......O..-", "....O..-....O...", "....O.......O...", "....O..-.oO.O.oo")
IB = ("r-----r-----R-r-", "5---R-r-..r-5-i-", "r-----r-----R-5-", "r---5-R-r-r-7-i-"); IW = ("D.....D.....D...", "D...D.....D.D.D.", "D.....D.....D...", "D...D.....D.D.N."); IG = ("D.....D.....D.U.", "D...D.U.D.U.D.U.", "D.....D.....D.U.", "D...D.U.D.D.D.N.")
# ピアノは、5つの音を、オクターブと、あいだの和音の音で、あつく弾く
P1 = "G#4,C#5,G#5:1.5 E5,G#5,E6:1.5 D#5,G#5,D#6:1 B4,E5,B5:1 G#4,C#5,G#5:1"; P2 = "F#4,B4,F#5:1.5 D#5,F#5,D#6:1.5 C#5,F#5,C#6:1 B4,E5,B5:1 G#4,C#5,G#5:1"; PR = {0: "C#6:.5 E6:.5 D#6:.5 B5:.5", 1: "G#5:2t C#6:2t E6:2t", 2: "B5:.5 E6:.5 G#6:.5 E6:.5"}
def theme(b0, rows, v=94, gh=True):      # rows: 2小節ごとの旋律 (声とギター, ピアノ, 返事)
    for j, (m_, p_, a_) in enumerate(rows): gh and ghost(b0 + j * 2, m_); octg(gO, b0 + j * 2, m_, v - 6); PN(b0 + j * 2, p_ + " " + PR[a_], v)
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
AVM = (8, 4, 3)      # 前奏の合唱は、旋律（ソ♯ ミ レ♯ シ）と半音でとなりになる音をよける（ド♯ と ソ♯ だけ）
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
def refrain(n, hard=1.0, leak=True):
    b0 = AT[n]
    for i in range(16):
        b = b0 + i; e = i % 4; L = i // 4; ped(b)
        if L == 0: dr(b, hard, K=C1K[e], S=C1S[e]); dr(b, .9 * hard, **(dict(RD="O.x.O.x.O.x.O.x.") if e != 2 else dict(RB="O...O...O...O...")))
        elif L == 1: dr(b, hard, K=C2K[e], S=C2S[e]); e < 3 and dr(b, .92 * hard, HH="O.o.O.o.O.o.O.o."); e == 3 and dr(b, .9 * hard, RD="O.x.O.x.........")
        elif L == 2: dr(b, hard, K="O...O...O...O..." if e < 3 else "O...O...O.O.O...", S="....O.......O..." if e < 3 else "....O...o.o.OOOO", RB="O...O...O...O..." if e < 3 else "O...O...........", H="..x...x...x...x.")
        else: dr(b, hard, K=C4K[e], S=("....O.......O...", "....O.......O..-", "o.o.o.o.O.O.O.O.", "O..O..O.O.......")[e]); e < 2 and dr(b, .9 * hard, T4="..x...x...x.x...", RD="O...O...O...O...")
        bass(b, BCH[i], 102); sub(b, "r-------r-------" if i != 15 else "r---------------", 85)
        FORM("pn", b, ("b,b+ . 5+ 1+ . 5+ 1+ 5+", "b,b+ . 5+ . 1+ 5+ . 1+")[e % 2] if i != 15 else "b,b+ . . . . . . .", 84, 29)
        if i not in (3, 7, 11, 15): ch("ps", b, ("..O...O.....O...", "..O...O...O.....", "O.....O.....O...")[i % 3], 76, 60, 77, n=3, gate=.6)
        if L == 0 and e and leak: octv("oj", b, ("", "1+ . 1++ . 5+ . 1++ 5+ . . 3++ . 5+ . 1++ .", "1+ 1++ . . 5+ . 3++ . . 1++ 5+ . 3++ . 5+ .", ". . 3+ 3++ . . 5+ . 1++ . 5+ . 3+ 5+ 1++ .")[e], 66); ch("pad", b, "O_______________", 74, 60, 78, gate=1.0, avoid=avr_(b))      # かくしている調が、もれる3小節だけ、電子の音
        if L in (0, 1, 3): ch("cho", b, "O_______________", 74, 58, 75, gate=1.0, avoid=avr_(b))
    wall(b0, WCH, 106 * hard); seq(gS, b0, SCH, 92, SHU)
    PN(b0 + 3, "r:2.5 A5:.5 D6:.5 F#6:.5", 82); PN(b0 + 7, "r:1.5 E5:.5 A5:.5 B5:.5 E6:.5 F#6:.5", 84); PN(b0 + 11, "r:1.5 A5:.5 F#5:.5 E5:.5 B5:1", 84); PN(b0 + 15, "C#5,G#5,C#6:.75 C#5,G#5,C#6:.75 C#5,G#5,C#6:2.5", 92, True)
    for q, c in ((0, "C1"), (2, "C2"), (4, "C1"), (8, "C2"), (12, "C1"), (15, "C2")): s.hit("kt", (b0 + q) * 4, c, 114 if q == 0 else 102)
    # 5行め: そっと言う
    c0 = b0 + 16
    for i in range(4):
        b = c0 + i; ped(b); FORM("pn", b, ("b,b+ . 5+ . 1+ . 3+ .", "b,b+ . 5+ . 1+ . 5+ .", "b,b+ . 5+ . 1+ 3+ 5+ .", "b,b+ . . . . . . .")[i], 74, 29); bass(b, ("r-------------..", "r-------5-------", "r---------------", "r-------........")[i], 88); sub(b, "r---------------" if i < 3 else "r-------........", 74)
        i < 2 and dr(b, .78, K="O.......O.......", SS="........O.......", H="x...x...x...x..."); ch("cho", b, "O_______________", 66, 58, 75, gate=1.0, avoid=av_(b) if i < 2 else AVM) if i < 3 else None
    seq(gS, c0, ("D...............", "D...............", "D...............", "D...........-..."), 84, SHU); [arp(c0 + i, "4 . 3 . 2 . 1 2", 70) for i in (0, 1)]; PN(c0, "C#5,E5:4", 72); PN(c0 + 1, "B4,D#5:4", 72); s.hit("kt", (c0 + 2) * 4, "C2", 84); dr(c0 + 2, .8, K="O...............")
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
# ============ 新しい音をステムにする ============
def custom(only=()):
    N = int(s.dur * SR); W = lambda n: not only or n in only; sv = lambda n, o: sf.write(s.path(n), (o * (.9 / max(1e-6, float(np.abs(o).max())))).astype(np.float32), SR, subtype="PCM_24")
    if W("pc") and PC_:      # えんぴつ（書く手の動き。1つの線ごとに、強さが変わる）
        o = np.zeros((N, 2), np.float32)
        for j, (q, n_, g, p) in enumerate(PC_): U.put(o, s.sec(q), U.pencil(n_, s.b / 4 * 1.0, j), g, p)
        sv("pc", o)
# ============ 調声 ============
def tune(x):
    n, q = k.where(x["bar"] * 4 + x["pos"]); L, up = x["len"], x["prev"] is not None and x["midi"] > x["prev"]
    if KIND[n] == "chorus": return ("!" if L >= .95 or x["head"] else "") + ("/" if up and x["midi"] >= x["prev"] + 7 else "") + ("~" if L >= 1.9 else "")
    if n in ("追伸", "二度目の追伸"): return "~" if L >= 1.9 else ""
    return ("?" if L <= .5 and not x["head"] and q % 1 > .01 else "") + ("/" if up and x["midi"] >= x["prev"] + 4 and L >= .9 else "") + ("~" if L >= 1.9 else "")
VX = k.vox(); VX.N["voc"] = NOTES; PCS = lambda b, d=0: [x for x in pcs(k.at(b)) if not ("maj" in k.at(b) and x == (split_(k.at(b))[0] + 11) % 12)] or pcs(k.at(b))      # ハモリは、長7度の音をよける（合唱とギターの根音と、となりになるので）
CHO = [n for n in ("サビ1", "サビ2", "サビ3") if ON(n)]; CN = [e for e in NOTES if k.where(e[0])[0] in CHO and e[0] < (AT[k.where(e[0])[0]] + 16) * 4 - .1]; VX.N["dbl1"] = CN; VX.N["dbl2"] = CN; VO = "clear"
VX.N["voc2"] = sorted(sum((VX.under(NOTES, PCS, (AT[n] + a) * 4 - .6, (AT[n] + z_) * 4 - .6) for n in CHO for a, z_ in ((2, 4), (4, 8), (10, 12), (14, 16))), [])); GH.sort(); VX.N["gho"] = GH
CL = dict(sCons=1.5, zCons=1.0, consMain=1, burst=1.1, rCons=.9)
def sing(only=()):
    W = lambda n: not only or n in only; DY = k.dyn({n: v for n, v in {"追伸": (-.30, -.30), "放課後": (-.26, -.06), "真夜中": (-.22, .16), "サビ1": (.24, .34), "きみの名前": (-.06, -.20)}.items() if ON(n)})
    c = [n for n in CHO]; DY = [x for x in DY if not any(AT[n] * 4 + 63.9 <= x[0] < AT[n] * 4 + 80 for n in c)] + sum(([[AT[n] * 4 + 64, -.12], [AT[n] * 4 + 70, -.06], [AT[n] * 4 + 78, -.14]] for n in c), []); DY = sorted(DY)      # サビの5行めは、そっと言う
    if W("voc"): VX.sing("voc", NOTES, VO, tune, {"verse": 9, "pre": 11, "chorus": 15, "bridge": 10, "outro": 11}, DY, more=dict(human=.18, hCons=1.8) | CL)
    if W("dbl1"): VX.sing("dbl1", CN, VO, tune, {"chorus": 10}, [], human=.4, more=SV_(.2, .985) | CL)
    if W("dbl2"): VX.sing("dbl2", CN, VO, tune, {"chorus": 10}, [], human=.4, more=SV_(.2, 1.02) | CL)
    if W("voc2") and VX.N["voc2"]: VX.sing("voc2", VX.N["voc2"], VO, lambda x: "", {"chorus": 9}, [], human=.3, more=SV_(.45, .97) | CL)
    if W("gho"): VX.sing("gho", GH, VO, lambda x: "~" if x["len"] >= 1.9 else "", {"solo": 12, "chorus": 10}, [], human=.2, more=SV_(.35, 1.0))
k.melodize(NOTES)
# ============ 混ぜる ============
LOUD = {"追伸": -19, "前奏": -11.2, "放課後": -14.6, "真夜中": -15.4, "サビ1": -10.6, "きみの名前": -14, "間奏": -11.0}
KTGT = [-4, 0, -2, -3, -3.4, -4.4, -6.2, -8.6, -13]; TOP = 0.0; MONO = 130; KICKS = ("kt",); BASSES = ("bs", "sub"); LEADS = {"前奏": ["pn"], "間奏": ["pn"], "*": []}; SKIP = ("mel",); FADE = 1.6; RAMP = .02; LUFS = -13.5; DESC = "仮（重音テト。好きな人にたのまれて、ほかの子へのラブレターを代わりに書く歌）"
def cfg(vocal=True):
    d, H = D_, H_; vk = lambda f=2300, a=3: dict(dyn=("voc", f, 1.5, a)) if vocal else {}
    C = {"kt": d(lv=-19.5, tr=(2, 0), peak=17, rm=-24, pl=-27, hl=-33), "bs": d(lv=-19.5, eq=[H(45), ("pk", 800, -1.5, .8), ("pk", 2600, -2, .9), ("lpf", 6500)], comp=(-3, 3, 8, 90), w=.6, lo=150, duck=1.5), "sub": d(lv=-24, eq=[H(25), ("lpf", 700)], duck=2),
        "pn": d(lv=-20, eq=[H(60), ("pk", 300, -1.5, 1), ("pk", 3000, 1, .9), ("hs", 8000, 1)], w=.9, pan=-.12, rm=-20, pl=-20, hl=-23, au={"前奏": 1.5, "間奏": 1.5, "サビ1": -1.0}, **vk(2300, 3)), "ps": d(lv=-23.5, eq=[H(180), ("pk", 420, -1.5, 1), ("pk", 3200, -1, 1)], w=.6, pan=.38, rm=-20, pl=-22, **vk(2600, 4)),
        "rh": d(lv=-23, au={"真夜中": -1.5}, eq=[H(110), ("pk", 350, -1.5, 1)], w=1.0, pan=-.12, rm=-20, pl=-18, hl=-22, **vk(2200, 2)), "wl": d(lv=-21, eq=[H(90), ("pk", 300, -2, 1), ("pk", 3200, -1.5, 1), ("hs", 9000, -1.5)], pan=-.88, rm=-24, pl=-26, **vk(2500, 4)), "wr": d(lv=-21, eq=[H(110), ("pk", 300, -2, 1), ("pk", 3200, -1.5, 1), ("hs", 9000, -1.5)], pan=.88, rm=-24, pl=-26, **vk(2500, 4)),
        "sm": d(lv=-23.5, eq=[H(160), ("pk", 420, -1.5, 1)], pan=-.5, rm=-22, pl=-24, **vk(2500, 3)), "cr": d(lv=-23, eq=[H(140), ("pk", 420, -1.5, 1)], pan=.45, rm=-20, pl=-21, hl=-26, **vk(2400, 2)), "cho": d(lv=-25, eq=[H(220), ("pk", 400, -2, 1)], w=1.2, pl=-18, hl=-20, **vk(2000, 3)),
        "oj": d(lv=-25, eq=[H(300), ("pk", 3400, -1.5, 1), ("hs", 9000, -2)], w=1.1, pan=-.15, duck=.8, pl=-15, hl=-18, **vk(2500, 4)), "ol": d(lv=-22.5, eq=[H(160), ("pk", 420, -1.5, 1), ("hs", 7000, -1)], comp=(-3, 3, 6, 80), pan=.22, rm=-22, pl=-18, hl=-21), "pad": d(lv=-24.5, eq=[H(200), ("pk", 350, -2, 1)], w=1.2, pl=-18, hl=-18, duck=1, **vk(2300, 3)),
        "gho": d(lv=-20.5, eq=[H(230), ("pk", 900, -1, 1), ("hs", 7000, 1)], w=1.1, pan=-.05, rm=-20, pl=-12, hl=-12), "pc": d(lv=-31, pan=.1, rm=-18), "_verbduck": dict(pl=2, hl=2, rm=.5)}
    if not vocal: C["mel"] = d(lv=-18)
    return C
LIFT = [(n, a, z_, g) for n, a, z_, g in (("放課後", 0, 2, .8), ("放課後", 8, 10, 1.6), ("真夜中", 0, 2.4, .8), ("真夜中", 7, 7.9, 1.2)) if ON(n)]      # 混ぜると埋もれる句だけ、少し上げる
VOX = dict(vx=VX, main="voc", space=5.5, lift=[((AT[n] + a) * 4, (AT[n] + z_) * 4, g) for n, a, z_, g in LIFT], duo=[("dbl1", -10, -.85, .2), ("dbl2", -10, .85, .2)], hold=2.0, bright=0, air=-15.5, back=[("voc2", 7.5, .75)], target={"*": 2.5, "追伸": 8, "放課後": 4.2, "真夜中": 3.8, "サビ1": 3.4, "きみの名前": 4.4}, plate={"*": -17, "追伸": -13, "放課後": -23, "真夜中": -20, "きみの名前": -15}, hall={"*": -23, "追伸": -14, "放課後": -29, "真夜中": -25, "きみの名前": -17})
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sing": sing(sys.argv[2:]); sys.exit()
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "fx": custom(sys.argv[2:]); sys.exit()
songrun.main(globals())
