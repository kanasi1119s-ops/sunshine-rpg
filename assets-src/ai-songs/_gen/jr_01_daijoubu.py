# JR 01「大丈夫の練習」（仮）Practicing "I'm Fine" — 重音テト（クリア）のボカロ。邦ロック（スリーピース）。4分の4・170・ニ長調（1場面だけヘ長調）。190小節・約4分28秒。
# 2026-11-30 人間「ギターとベースとドラムの3点のみのテンポ170の曲を作りましょう。ジャンルは邦ロック。ギターは和音、ベースはメロディ、ドラムはテクニカルなフィル。
#   入れてください。ボカロ曲にします。ボカロですが人間っぽく歌ってください。コンセプトは優しい嘘。」
# 楽器: ギター（左右の和音。静かな場面は同じギターで和音をほどいて弾く）・指弾きのベース・ドラム だけ。シンセ・鍵盤・効果音は入れない。
#   ギターは和音だけ（単音のリードやソロは弾かない）。見本2（16分のカッティング）は使わない。ブリッジミュートの刻みも使わない。
#   ベースが旋律を受け持つ: フックとソロはベースが主旋律。歌の場面は、和音の音とつなぎの音で歌の合間を歩く。
#   ドラム: 場面ごとに手で書いた型（ゴースト・強弱・オープンハイハット・ライド）＋4小節・8小節ごとのテクニカルなフィル
#     （リニア・6連のタム・32分のスネア・実際のドラマーのフィル（GMD）・3つ割りのキメ）。
# 形: くじ（form_dice.py --skeleton 1701 270 170）の骨組みのまま。始まり＝歌なしのフックを全員で／終わり＝だんだん楽器が抜けて、ベースだけ残る。
# 物語（優しい嘘）: 遠くの町へ夢を追って行く「きみ」に、「だいじょうぶ」と笑って手をふる。ほんとうは行かないでほしかった。
#   毎朝かがみの前で「だいじょうぶ」を言えるようにする。電話の向こうではしゃぐ声に「よかったね」と言うたび、胸がきしむ。
#   新しい場面（ヘ長調）で本音: ほんとうは止めたかった。でも止めたら、きみの夢がかれてしまう。だから、やさしいほうの嘘をえらんだ。
#   最後: 嘘の中にもほんとうがある（きみのしあわせを願う気持ち）。あしたもかがみの前で言ってみる。——楽器が抜けて、ベースだけが残る（ひとりの部屋）。
# この曲だけのもの: 「止まる」1小節で、伴奏が全部消えて、歌だけが「だいじょうぶ」と言う（かがみの前のひとりごと）。
# 歌詞: 曲名の言葉（大丈夫の練習）はそのまま歌わない（「だいじょうぶ」は使う・「練習」は使わない）。
from kp10_lib import *
import gtr2_lib as G2
import os as _os, random as _rnd
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("61", "daijoubu", "大丈夫の練習（仮）", "Practicing I'm Fine", 170, 4, "D", "major", "邦ロック（スリーピース・ボカロ）")
S.kit = "crocell-punch"; S.flags = "--bass finger --ref-tone glossy-jrock " + S.flags + " --space room --space-wet 0.07"
KD = Key("D", "major"); KF = Key("F", "major"); SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)

HK = ["Gmaj7", "A6", "F#m7", "Bm7", "Em9", "A7sus4", "Dmaj7", "Bb"]                            # フック: IV から始まり、最後に♭VI で浮く
CH = ["D", "F#/A#", "Bm7", "D/A", "Gmaj7", "Gm6", "F#m7", "B7"]                                 # サビ: ベースが D → A# → B → A と半音で動く。Gm6（借りた和音）で陰る
CH2 = ["Em7", "A/G", "F#m7", "Bm7", "Gmaj7", "Gm6", "A7sus4", "A7"]
SB = ["Bm7", "G6", "D/F#", "Em7", "Bm7", "Gmaj7", "Em7", "A7sus4"]                              # サビ（別の和音）
BB = ["Em7", "A/E", "F#m7", "Bm7", "Gm6", "D/F#", "Em7", "A7sus4"]                              # B
scene("フック1", 12, "drop", HK + ["Gmaj7", "A6", "Bm7", "A7sus4"])
scene("サビ0", 8, "chorus", SB)
scene("ソロ", 6, "solo", ["Bm7", "Em7", "A7", "Dmaj7", "Gmaj7", "A7sus4"])
scene("サビ1", 16, "chorus", CH + CH2)
scene("ドロップ", 8, "drop", ["Bm", "Gmaj7", "Em7", "F#7"] * 2)
scene("A1", 12, "verse", ["Dmaj7", "Em7", "F#m7", "Gmaj7"] * 2 + ["Dmaj7", "Em7", "Bb", "C"])
scene("フック2", 8, "drop", HK)
scene("静か1", 8, "bridge", ["Gmaj7", "Gmaj7", "F#m7", "F#m7", "Em7", "Em7", "A7sus4", "A7sus4"])
scene("止まる", 1, "break", ["A7sus4"])
scene("B1", 10, "pre", BB + ["E7", "A7sus4"])
scene("フック3", 6, "drop", HK[:6])
scene("静か2", 8, "bridge", ["Bm7", "Bm7", "Gmaj7", "Gmaj7", "Em7", "Em7", "F#7sus4", "F#7"])
scene("サビ2", 16, "chorus", CH + CH2)
scene("B2", 16, "pre", BB * 2)
scene("サビ3", 8, "chorus", ["Gmaj7", "A/G", "F#m7", "Bm7", "Em7", "F#7", "Bm7", "A7"])
scene("本音", 16, "verse", ["Bbmaj7", "C6", "Am7", "Dm7", "Gm7", "C7sus4", "Fmaj7", "Fmaj7"] + ["Bbmaj7", "C6", "Am7", "Dm7", "Gm7", "C7sus4", "Bbmaj7", "A7"])
scene("静か3", 8, "bridge", ["Gmaj7", "Gmaj7", "Bm7", "Bm7", "Em7", "Em7", "A7sus4", "A7"])
scene("B3", 16, "pre", BB + ["Em7", "A/E", "F#m7", "Bm7", "Gmaj7", "Gm6", "A7sus4", "A7"])
scene("A2", 7, "outro", ["Dmaj7", "Em7", "F#m7", "Gmaj7", "Em7", "A7sus4", "Dmaj7"])
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
HONNE = set(S.sc("本音"))
SCD = {2, 4, 6, 7, 9, 11, 1}; SCF = {5, 7, 9, 10, 0, 2, 4}
def scl(b): return SCF if b in HONNE else SCD

D = S.drumkit(); LY = Lyrics(S); NO = "." * 16

# ================= 楽器（ギター2本・ベース・ドラムだけ）=================
BASS = S.track("指弾きのベース", "bass", **{**rock_bass_spec(0.2), "ampDrive": 0.3})
GSP = lambda v, pn: {**{k: v_ for k, v_ in rock_gtr_spec(v, pn).items() if k != "guitarTone"}, "sustain": 3.0, "release": 0.9}      # 音色プリセットなし（内蔵の歪み）＋録音ギター
GL = [S.track(f"Lギター{i + 1}弦め", "distGuitar", **GSP(0.125, -0.62)) for i in range(6)]
GR = [S.track(f"Rギター{i + 1}弦め", "distGuitar", **GSP(0.12, 0.62)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 1701), G2.Strummer(GR, S, 1702)
for _st in (SL, SR): _st.gap = 0.0
import re as _re


def simple(ch):
    """歪んだギター用に三和音にする（7・6・9 を落とす。sus4 は残す）"""
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")


TRI = [None]
def shapes(b):
    c = simple(S.chords[b]); lo = G2.low_shape(c, with_third=True); TRI[0] = G2.triad(c, TRI[0], top_lo=64, top_hi=72, groups=((2, 3, 4), (3, 4, 5))); return lo, TRI[0]


def gtr(b, pl, pr=None, feel=8, fl=None, fr=None, left=True, right=True):
    """左右のギター。左は根音が下の形、右は高い側の三和音（別の形を弾く）"""
    lo, hi = shapes(b)
    if left: SL.bar(b, pl, lo, feel=fl or feel)
    if right: SR.bar(b, pr or pl, hi, feel=fr or feel)


def garp(b, pat, which="R"):
    """和音をほどいて弾く（静かな場面）。pat は弦の番号（0＝形のいちばん低い弦）"""
    c = simple(S.chords[b]); sh = G2.open_shape(c) or G2.low_shape(c, with_third=True)
    (SR if which == "R" else SL).arp(b, pat, sh)


# かき鳴らしの型（8分で手を振る: 0・4・8・12 マスはダウン、2・6・10・14 マスはアップ）
G8 = ("D-u-D-u-D-U-d-u-", "D-u-d-U-D-u-d-U-", "D---D-U---U-D-u-", "D-u-D-U---U-D-U-")
G8R = ("D-U-d-u-D-U-d-u-", "D---d-U-D-u-d-U-", "D-u-D-u-d-U-D-U-", "D-U---U-D-U-d-u-")
TRES = ("D--U--D-D--U--D-", "D--U--D-d--U--D-")        # 3・3・2 のかき鳴らし（16分で手を振る）
HALF = ("D-------D-u-D---", "D-------D---d-U-")        # 半分の速さのサビ: のばして、後ろでかき鳴らす

# ================= ベース（旋律）=================
def bmel(b, line, key=None): BASS.bar(b, (key or KD).mel(line, oct=2))
def bwalk(b, pat, steps): walk(S, BASS, b, pat, steps, 28, scl(b))
# フックのベースの旋律（ニ長調: 1＝D2）。和音の音と、そのあいだを半音でつなぐ音
HB = ["4:0.5 4':0.5 3':0.5 1':0.5 7:0.5 5:0.5 6:0.5 7:0.5", "1':1 5:0.5 3:0.5 #4:0.5 5:0.5 1':0.5 7:0.5",
      "6:0.5 3':1 2':0.5 1':0.5 6:0.5 5:0.5 #5:0.5", "6:1.5 1':0.5 2':0.5 3':0.5 2':0.5 1':0.5",
      "2:0.5 2':0.5 1':0.5 7:0.5 5:0.5 2':1 #2:0.5", "3:1 5:0.5 1':0.5 7:0.5 6:0.5 5:0.5 #4:0.5",
      "1:0.5 5:0.5 3':1 2':0.5 1':0.5 7:0.5 6:0.5", "b6:1 b3':0.5 2':0.5 1':0.5 b7:0.5 b6:0.5 5:0.5"]
HB2 = ["4:0.5 7:0.5 2':0.5 3':0.5 #4':1 3':0.5 2':0.5", "5:0.5 1':0.5 3':1 2':0.5 1':0.5 7:0.5 #5:0.5", "6:1 1':0.5 3':0.5 5':1 3':0.5 1':0.5", "5:0.5 5:0.5 1':0.5 2':0.5 #4:1 5:1"]
SOLO = ["6,:0.5 2:0.5 3:0.5 4:0.5 6:0.5 1':0.5 2':0.5 3':0.5", "2:0.5 4:0.5 5:0.5 1':1 7:0.5 5:0.5 4:0.5",
        "5:0.25 6:0.25 7:0.25 1':0.25 2':1 1':0.5 7:0.5 5:0.5 3:0.5", "1:0.5 3:0.5 5:0.5 7:0.5 3':1.5 2':0.5",
        "4:0.5 4':0.5 3':0.5 2':0.5 1':0.5 7:0.5 6:0.5 5:0.5", "5:1 4:0.5 2:0.5 5:0.25 6:0.25 1':0.25 2':0.25 4':1"]


# ================= ドラム（手で書いた型＋テクニカルなフィル）=================
LIB = Library(seed=1701)
GR_ = {   # 場面の土台。k キック／s スネア（o ゴースト・x ふつう・X 強い）／h ハイハット（O オープン）／c シンバル（r ライド・u ライドのベル・c クラッシュ・n チャイナ・s スプラッシュ）
    "tres": [dict(k="X.....X.....X...", s="....X..o.o..X..o", h="X.x.X.x.X.x.X.xO"), dict(k="X.....X...X.X...", s="....X..o....X.o.", h="X.x.X.x.X.x.X.x.")],
    "rock": [dict(k="X.....x.X.x.....", s="....X.......X..o", h="x.x.x.x.x.x.x.x."), dict(k="X.....x.X.....x.", s="....X..o....X...", h="x.x.x.x.x.x.x.xO")],
    "ride": [dict(k="X.....x.X.x.....", s="....X..o....X...", h=NO, c="r.r.u.r.r.r.u.r."), dict(k="X.....x...x.X...", s="....X.......X.o.", h=NO, c="r.r.u.r.r.r.u.r.")],
    "two": [dict(k="X...X...X...X...", s="..x...X...x...X.", h="x.x.x.x.x.x.x.x."), dict(k="X...X...X.X.X...", s="..x...X...x...X.", h="x.x.x.x.x.x.x.xO")],
    "half": [dict(k="X.........x.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...x.....", s="........X.....o.", h="x.x.x.x.x.x.x.x.")],
    "laid": [dict(k="X.........X.....", s="........X.......", h="x...x...x...x..."), dict(k="X.......x.X.....", s="........X...o...", h="x...x...x...x...")],
    "rim": [dict(k="X...........x...", s=NO, h=NO, c="r...r...r...r..."), dict(k="X.......x.......", s=NO, h=NO, c="r...r...r...r...")],
}
LIN8 = ["SK1KSK4K", "1K2K4KSN", "SS1K22K4", "SKS1K2K4", "1S2S4KKN", "SK2K4K4N"]       # リニア（同時に2つ鳴らさない）: S スネア・K キック・1〜4 タム・N チャイナ
LIN4 = ["SK1K", "1K4K", "SS4K", "K2K4", "S1S4"]
TR = _rnd.Random(1701)


def bar_of(kind, i):
    g = GR_[kind][i % 2]; return {"k": g["k"], "s": g["s"], "h": g["h"], "t": NO, "c": g.get("c", NO)}


def put_lin(bar, seq):
    st = 16 - len(seq); L = {k: list(bar[k]) for k in "kshtc"}
    for j, ch in enumerate(seq):
        p = st + j
        for k in "kshtc": L[k][p] = "."
        if ch == "S": L["s"][p] = "X" if j == 0 else "x"
        elif ch == "K": L["k"][p] = "x"
        elif ch == "N": L["c"][p] = "N"; L["k"][p] = "X"
        else: L["t"][p] = ch
    for k in "kshtc": bar[k] = "".join(L[k])


def sext(b, beats=2):
    """6連のタム下り（最後の beats 拍）。高いタム→低いタム、4つごとに強く"""
    n = beats * 6; names = ["C4", "C4", "A3", "A3", "F3", "D3"]
    D.tom(b, f"R:{4 - beats:g} " + " ".join(f"{names[q * 6 // n]}:{1 / 6:.4f}" + ("!" if q % 3 == 0 else "") for q in range(n)))


def drum(b, kind, i, fill=None, crash_=False, splash=False):
    """1小節のドラム。fill: None／'lin4'（最後の1拍のリニア）／'lin8'（最後の2拍）／'sext'（6連のタム）／'snare32'（32分のスネア）／'gmd'（実際のドラマーのフィル）／'kime'（3つ割りのキメ）"""
    bar = bar_of(kind, i); tom_line = None
    if fill == "lin4": put_lin(bar, TR.choice(LIN4))
    elif fill == "lin8": put_lin(bar, TR.choice(LIN8))
    elif fill == "sext": bar["s"] = bar["s"][:8] + "." * 8; bar["h"] = bar["h"][:8] + "." * 8; bar["k"] = bar["k"][:8] + "X......."; bar["c"] = bar["c"][:8] + "." * 8; tom_line = True
    elif fill == "snare32": bar["s"] = bar["s"][:12] + "...."; bar["h"] = bar["h"][:12] + "...."; bar["k"] = bar["k"][:12] + "...X"
    elif fill == "kime": bar.update(k="X..X..X..X..X...", s="X..X..X..X..X...", h=NO, c="c..s..c..s..n...")
    elif fill == "gmd":
        g = LIB.gmd_fill_bar(bpm=170, energy=(0.55, 1.0))
        if g: bar.update({k: g[k] for k in "kshtc"})
        else: put_lin(bar, TR.choice(LIN8))
    if crash_: bar["c"] = "C" + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]
    if splash and bar["c"][14] == "." and bar["t"][14] == ".": c = list(bar["c"]); c[14] = "s"; bar["c"] = "".join(c); bar["h"] = bar["h"][:14] + ".."
    put_bar(D, b, bar)
    if tom_line: sext(b, 2)
    if fill == "snare32": D.S[b] = D.S[b][:12] + "oxxX"                                      # 最後の1拍はスネアだけ、だんだん強く


def fills_for(i, L, quiet=False):
    """場面の中の位置で、フィルの種類を決める（同じ種類を続けない）"""
    if i == L - 1: return ("sext", "gmd", "lin8", "kime")[TR.randrange(4)] if not quiet else "lin4"
    if i % 8 == 7: return ("gmd", "lin8", "sext")[TR.randrange(3)] if not quiet else "lin4"
    if i % 4 == 3: return ("lin4", "snare32", "lin4")[TR.randrange(3)]
    return None


# ================= 歌（ニ長調: 1＝D4・ヘ長調: 1＝F4。テトの音域 A3〜F#5。この曲は A3〜E5）=================
V = Voice(S, vol=0.17, delay=0.18, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KD, V, LY, oct=4); SGF = Singer(S, KF, V, LY, oct=4); R_ = ("R", "", "")
# サビ0（別の和音）: 低い音から6度以上跳ぶ
SG.sing("サビ0", [("x-x-x--x-xx-x-x-", "5, 3 3 2 3 5 6 5", "だいじょうぶだよと"), ("x---x-x---------", "3 2 1", "わらった"),
                 ("x-x-x--x-xx-x-x-", "6, 4 4 3 4 6 5 4", "ほんとうのこえは"), ("x---x-x---------", "3 2 3", "しまった"),
                 ("x-x-x--x-xx-x-x-", "5, 3 5 6 1' 7 6 5", "やさしいうそなら"), ("x-x-x---x---x---", "6 5 3 2 3", "ゆるされる"),
                 ("x-x-x--x-xx-x-x-", "6, 4 4 5 6 5 4 3", "そうしんじていた"), ("x-x-x---x---x---", "2 1 2 3 1", "きみのため")])
# サビ（1回め）: 同じ音を連打してから跳ぶ
CR = lambda a, hi, rest: f"{a} {a} {a} {a} {hi} {rest}"
SG.sing("サビ1", [("x-x-x--x-x-x-x--", "5 5 5 5 1' 7 6", "へいきへいきって"), ("x-x-x--x----x---", "5 3 5 6 5", "てをふるよ"),
                 ("x-x-x-x--x-x-x-x", "5 5 5 5 2' 1' 7 6", "なきそうなかおは"), ("x-x-x--x----x---", "5 3 2 1 2", "うしろむき"),
                 ("x-x-x-x--x-x-x-x", "6 6 6 6 2' 1' 7 6", "きみのゆめのみち"), ("x-x-x--x----x---", "5 6 1' 7 6", "じゃましない"),
                 ("x-x-x-x--x-x-x-x", "5 5 5 5 3' 2' 1' 6", "とおくへいくなら"), ("x---x-x---------", "1' 2' 1'", "わらって"),
                 ("x-x-x--x-x-x-x--", "3' 3' 3' 2' 1' 6 5", "だいじょうぶだって"), ("x-x-x--x----x---", "6 5 3 5 6", "なんかいも"),
                 ("x-x-x--x-x-x-x--", "6 6 6 6 2' 1' 6", "かがみにいったよ"), ("x-x-x--x----x---", "5 6 1' 2' 1'", "くりかえし"),
                 ("x-x-x--x-x-x-x--", "5 5 5 5 3' 2' 1'", "うそがじょうずに"), ("x-x-x--x----x---", "6 5 6 1' 7", "なるたびに"),
                 ("x-x-x-x--x-x-x-x", "6 6 6 6 2' 1' 7 6", "ほんとのわたしが"), ("x-x-x--x----x---", "5 3 2 1 1", "とおくなる")])
# A1: 休みから入って、最後をのばす
SG.sing("A1", [("..x-x-xx-x-x----", "3 3 5 3 2 1", "あさのでんしゃ"), ("x-x--x-x-x-x----", "2 3 5 6 5 3", "まどにうつる"),
              ("..x-x-xx-x-x----", "3 3 5 6 5 3", "ねむいかおに"), ("x-x--x-x-x-x----", "2 1 2 3 2 1", "くちをあげて"),
              ("..x-x-xx-x-x----", "5 5 6 1' 6 5", "きみがゆめを"), ("x-x--x-x-x-x----", "6 5 3 5 6 5", "はなすたびに"),
              ("..x-x-x-x-x-----", "6 6 5 6 1'", "すごいねって"), ("x-x--x-x-x-x----", "2' 1' 6 5 3 5", "いえるわたし"),
              ("..x-x-xx-x-x----", "3 3 5 3 2 1", "それはうそじゃ"), ("x-x--x-x-x-x----", "2 3 5 6 1' 7", "ないよでもね"),
              ("..x-x-xx-x-x----", "1' 7 6 5 b7 6", "すこしだけね"), ("x-x-x-x-x-------", "5 4 3 2 3", "さびしいの")])
# 静か1: 低い音から6度以上跳ぶ（4小節の句）
SG.sing("静か1", [("x---x-x--x-x-x-x", "5, 3 3 5 3 2 1", "ひとりのよるに"), ("x---x-x--x-x-x-x", "6, 4 4 6 5 4 3", "あかりをけした"), ("x-------x-------", "2 1", "ねえ"), R_,
                 ("xx-x-x-x-x-x--x-", "5, 3 3 4 5 6 5 3", "きこえないように"),
                 ("x---x-x--x-x-x-x", "4 3 2 3 4 3 2", "ちいさくないた"), ("x---------------", "1", "の"), R_])
SG.sing("止まる", [("x-x-x-x-x-------", "3 3 2 1 1", "だいじょうぶ")])                          # 伴奏が全部消えて、歌だけ
# B1: 2小節の句
SG.sing("B1", [("x-x-x--x-x-x-x--", "2 2 3 4 3 2 1", "でんわのむこう"), ("x-x--x-x-x-x----", "2 3 4 5 4 3", "きみがはしゃぐ"),
              ("x-x-x--x-x-x-x--", "3 3 4 5 6 5 4", "あたらしいまち"), ("x-x-x--x-x-x-x--", "5 4 3 2 3 4 2", "あたらしいひと"),
              ("x-x-x-x-x-------", "4 4 5 6 5", "よかったねって"), ("x-x--x-x-x-x----", "4 3 2 3 4 5", "いうたびにね"),
              ("x-x--x-x-x-x----", "1' 7 6 5 6 7", "むねのおくが"), ("x-x--x-x-x-x----", "1' 2' 1' 7 6 5", "きしむおとが"),
              ("x-x-x--x-x-x-x--", "#5 #5 6 7 1' 7 6", "きこえないふり"), ("x---x---x-------", "#5 6 7", "してた")])
# 静か2: 休みから入って、最後をのばす
SG.sing("静か2", [("....x-x-x-x-x---", "5 6 1' 7 6", "ほんとうは"), ("x-x-x-x-x-------", "5 3 5 6 5", "いかないで"),
                 ("....x-x-x-x-x-x-", "5 6 1' 2' 1' 7", "そのひとこと"), ("x-x-x-x-x-------", "6 5 3 2 3", "のみこんだ"),
                 ("....x-x-x-x-x-x-", "3 5 6 5 3 2", "きみのせなか"), ("x-x-x-x-x-x-----", "1 2 3 5 6 5", "おすてのひら"),
                 ("....x-x-x-x-x-x-", "5 6 7 1' 2' 1'", "ふるえてたの"), ("x---x---x-------", "7 #4 #5", "しってた")])
# サビ2（半分の速さ）: 5小節の句
SG.sing("サビ2", [("x-x-x-xx-x-x-x--", "5 5 5 5 1' 7 6 5", "だいじょうぶだよと"), ("x-x-x-xx-x-x-x--", "3 3 3 3 6 5 3 2", "なんどもなんども"), ("x---x---x---x---", "3 5 6 5", "ことばに"), ("x---x---x---x---", "3 2 1 2", "してきた"), ("x---------------", "3", "の"),
                 ("x-x-x-xx-x-x-x--", "6 6 6 6 2' 1' 7 6", "つよがりのかさで"), ("x-x--x-x-x-x-x--", "5 5 5 5 1' 7 6", "あめをよけてた"), ("x---x---x-------", "5 3 5", "ぬれて"), ("x---x---x---x---", "6 5 6 1'", "いたのは"), ("x---x---x-------", "2' 1' 2'", "こころ"),
                 ("x-x-x-xx-x-x-x--", "3' 3' 3' 3' 2' 1' 7 6", "やさしいうそほど"), ("x-x--x-x-x-x-x--", "6 6 6 6 1' 7 6", "おもくなるのね"), ("x---x---x---x---", "5 3 5 6", "それでも"), ("x---x---x---x---", "1' 7 6 5", "きみには"), ("x---x---x---x---", "6 5 3 1", "わらうよ"), R_])
# B2: 1拍早く食って入る（句の頭の2音を、前の小節の4拍目に置く）
SG.sing("B2", [("x--x-x-x-x-x----", "2 3 4 3 2 1", "とおりすぎる"), ("x--x-x-x-x-x-x-x", "2 3 4 5 4 3 5 5", "ふゆのかぜにきみ"),
              ("x-x-x-x---------", "6 5 4 3", "のにおい"), ("x--x-x-x-x-x-x-x", "4 3 2 3 4 5 5 6", "さがしていたへん"),
              ("x-x-x-x---------", "7 6 5 6", "じのない"), ("x--x-x-x-x-x-x-x", "5 6 5 4 3 2 3 4", "めっせーじをよみか"),
              ("x-x-x-x---------", "5 4 3 2", "えしてね"), ("x-x-x-x-----x-x-", "3 2 1 2 3 4", "むるよるだい"),
              ("x-x-x-x---------", "5 6 5 4", "じょうぶの"), ("x--x-x-x-x--x-x-", "3 4 5 6 5 5 6", "かずだけねほん"),
              ("x-x-x-x---------", "7 1' 7 6", "とがへる"), ("x--x-x-x-x--x-x-", "5 6 7 1' 7 5 6", "きがしたのそれ"),
              ("x-x-x-x---------", "7 1' 2' 1'", "でもいい"), ("x--x-x-x-x-x-x-x", "7 6 5 6 7 1' 1' 2'", "きみのみちがひか"),
              ("x-x-x-x---------", "3' 2' 1' 7", "るのなら"), ("x-x-x-x-x-------", "6 5 6 7 6", "それでいい")])
# サビ3（半分の速さ）: 2小節の句
SG.sing("サビ3", [("x--x-x-x-x-x----", "3' 2' 1' 7 1' 2'", "きみがいない"), ("x---x---x-x-x-x-", "3' 2' 1' 6 5 6", "まちのそらも"),
                 ("x--x-x-x-x-x----", "2' 1' 7 6 7 1'", "おなじいろで"), ("x---x---x-x-x-x-", "2' 1' 7 5 6 5", "はれてるかな"),
                 ("x-x-x-x-x-------", "6 6 7 1' 2'", "わたしはね"), ("x---x---x---x---", "3' 2' 1' 6", "げんきだ"),
                 ("x-x-x-x-x-------", "6 7 1' 2' 3'", "それだけは"), ("x---x---x---x---", "2' 1' 2' 1'", "ほんとよ")])
# 本音（ヘ長調。1＝F4）: 低い音から6度以上跳ぶ
SGF.sing("本音", [("x--x-x-x-x-x----", "5, 3 3 4 5 3", "ほんとうはね"), ("x-x-x--x-xx-x-x-", "6, 4 4 5 6 5 4 3", "いってほしくなかった"), ("x---x---x-x-x---", "2 3 4 3 2", "なきながら"), R_,
                 ("x-x-x-x-x-------", "5, 3 4 5 6", "とめたかった"), ("x-x--x-x-x--x-x-", "6 5 4 3 4 5 6", "そでをつかんで"), ("x---x---x-x-x-x-", "1' 7 6 5 6 5", "いかないでと"), R_,
                 ("x-x-x-x-x-------", "6, 4 5 6 1'", "でもそれじゃ"), ("x--x-x-x-x-x----", "2' 1' 6 5 6 1'", "きみのゆめが"), ("x---x---x-x-x-x-", "2' 1' 6 5 4 5", "かれてしまう"), R_,
                 ("x--x-x-x-x-x----", "5, 3 4 5 6 5", "だからうそを"), ("x--x-x-x-x-x----", "1' 2' 1' 6 5 6", "えらんだのよ"), ("x-x--x-x-x--x-x-", "4 5 6 5 4 3 2", "やさしいほうの"), R_])
# 静か3: 小節のまん中から入る
SG.sing("静か3", [("........x-x-x-x-", "5 6 1' 7", "あのひの"), ("x-x-x-x---------", "6 5 3 5", "ほーむで"),
                 ("........x-x-x-x-", "5 6 1' 2'", "てをふる"), ("x-x-x-x---------", "1' 6 5 6", "きみのせ"),
                 ("........x-x-x-x-", "3 5 6 5", "みえなく"), ("x-x-x-x---------", "3 2 1 2", "なるまで"),
                 ("........x-x-x-x-", "5 6 1' 2'", "えがおで"), ("x-x-x-x---------", "3' 2' 1' 7", "いたのよ")])
# B3: 1拍早く食って入る（強く）
SG.sing("B3", [("x-x-x-x-x-------", "3 3 2 1 1", "だいじょうぶ"), ("x-x--x-x-x-x-x-x", "2 3 4 5 6 5 5 6", "そのことばはきみ"),
              ("x-x-x-x---------", "1' 7 6 5", "をまもる"), ("x-x--x-x-x-x-x-x", "6 5 4 3 4 5 5 6", "ためのたてでわた"),
              ("x-x-x-x---------", "1' 7 6 5", "しのこと"), ("x-x--x-x-x-x-x-x", "6 5 6 7 1' 7 5 6", "もまもるためのか"),
              ("x-x-x-x-x-------", "7 1' 2' 1' 7", "べでもあった"), ("x-x--x-x-x-x-x-x", "7 6 5 6 7 1' 1' 2'", "いまわかるようそ"),
              ("x-x-x-x---------", "3' 2' 1' 7", "のなかに"), ("x-x--x-x-x-x-x-x", "1' 7 6 7 1' 2' 1' 2'", "ほんとがあるきみ"),
              ("x-x-x-x---------", "3' 2' 1' 2'", "のしあわ"), ("x-x--x-x-x-x-x-x", "3' 2' 1' 7 6 5 1' 2'", "せねがうきもちそ"),
              ("x-x-x-x---------", "3' 3' 2' 1'", "れだけは"), ("x-x--x-x-x--x-x-", "2' 1' 6 5 6 1' 2'", "ねうそじゃないう"),
              ("x-x-x-x-x-------", "3' 2' 1' 7 1'", "そじゃないよ"), ("x---x---x-------", "2' 1' 1'", "だから")])
# A2: 休みから入って、最後をのばす。ここで楽器がだんだん抜けて、ベースだけ残る
SG.sing("A2", [("..x-x-x-x-x-x---", "3 3 5 3 2 1", "あしたもまた"), ("x-x-x-x-x-x-----", "2 3 5 6 5 3", "かがみのまえ"),
              ("..x-x-x-x-x-x---", "3 3 5 6 5 3", "くちをあげて"), ("x-x-x-x-x-------", "2 1 2 3 1", "いってみるよ"),
              ("..x-x-x-x-x-----", "5 3 2 1 1", "だいじょうぶ"), R_, R_])
BADS = SG.BAD + SGF.BAD
if BADS:
    for x in BADS: print("  ×", x)
    raise SystemExit("歌の音の数と歌詞の拍の数が合わない")


# ================= 伴奏 =================
BW8 = (("x-x-x-x-x-x-x-x-", "0 2 4 7 6 4 2 1"), ("x-x-x-x-x-x-x-x-", "0 7 6 4 2 4 6 7"), ("x---x-x-x-x-x-x-", "0 4 5 4 2 a 0"), ("x-x-x-x-x---x-x-", "0 0 7 6 4 2 1"),
       ("x-x-x---x-x-x-x-", "0 4 7 8 7 4 2"), ("x---x-x---x-x-x-", "0 2 4 2 a b"))
BW4 = (("x---x---x---x---", "0 4 2 4"), ("x-------x---x-x-", "0 4 5 7"), ("x---x-----x-x---", "0 7 6 4"), ("x-----x-x---x---", "0 2 4 5"))
BWQ = (("x---------------", "0"), ("x-------x-------", "0 4"), ("x-----------x-x-", "0 2 4"), ("x-------x---x---", "0 7 4"))
KIME_G, KIME_B = "D--U--D--U--D---", "x--x--x--x--x---"


def loud(b, n, i, L, kind, gl, gr, fl=8, fr=8, bpat=None, crash_at=(0,), quiet=False, left=True, right=True, splash=False):
    """全員の小節: ドラム（土台＋フィル）・左右のギター・ベース。キメの小節は全員で3つ割り"""
    f = fills_for(i, L, quiet); drum(b, kind, i, fill=f, crash_=i in crash_at, splash=splash)
    if f == "kime":
        gtr(b, KIME_G, feel=16, left=left, right=right); walk(S, BASS, b, KIME_B, "0 0 4 7 0", 28, scl(b)); return
    gtr(b, gl, gr, fl=fl, fr=fr, left=left, right=right)
    if bpat: bwalk(b, *bpat)


for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n.startswith("フック"):                                            # 歌なしのフック: ベースが主旋律。ギターは左が3・3・2、右が8分
        loud(b, n, i, L, "tres" if n != "フック2" else "ride", TRES[i % 2], G8[i % 4], fl=16, crash_at=(0, 8), splash=i % 4 == 1)
        if fills_for(i, L) != "kime": bmel(b, (HB + HB2)[i] if n == "フック1" else HB[i % 8])
    elif n == "サビ0":                                                    # 別の和音の最初のサビ: 8分のかき鳴らし、ベースは歌の合間を歩く
        loud(b, n, i, L, "rock", G8[i % 4], G8R[i % 4], bpat=BW8[i % 6], crash_at=(0, 4))
    elif n == "ソロ":                                                     # ベースのソロ。ギターは半分の速さでのばす、ドラムはライド
        loud(b, n, i, L, "ride", HALF[i % 2], HALF[(i + 1) % 2], crash_at=(0,))
        if not last: bmel(b, SOLO[i])
    elif n in ("サビ1",):
        loud(b, n, i, L, "tres", G8[i % 4], G8R[(i + 1) % 4], bpat=BW8[(i + 2) % 6], crash_at=(0, 8), splash=i % 4 == 2)
    elif n == "ドロップ":                                                 # 3・3・2 で全員がそろう。ベースは根音とオクターブで跳ねる
        loud(b, n, i, L, "tres", TRES[i % 2], TRES[(i + 1) % 2], fl=16, fr=16, bpat=("x--x--x-x--x--x-", "0 7 0 4 0 7 6 4"), crash_at=(0, 4))
        if i % 2 == 1 and not last: c_ = list(D.S[b]); D.cym(b, "R:1 B2:1 R:1 B2:1")                 # 2・4拍にチャイナ
    elif n == "A1":                                                       # 朝の電車: あと乗りのハーフ。右は和音をほどき、左はのばす
        drum(b, "laid" if i < 8 else "half", i, fill=fills_for(i, L, quiet=i < 8), crash_=i == 8)
        garp(b, ("0-1-2-3-2-1-2-3-", "0-2-1-3-2-4-3-1-")[i % 2]); SL.bar(b, "D-------D-------" if i >= 8 else "D---------------", G2.low_shape(simple(S.chords[b]), with_third=True))
        bwalk(b, *(BW4[i % 4] if i < 8 else BW8[i % 6]))
    elif n in ("静か1", "静か2", "静か3"):                                 # 静か: ほどいた和音。左はあとから。ドラムは後半だけ（ライドを4分で）
        garp(b, ("0-1-2-3-4-3-2-1-", "0---2-1-3---4-2-", "0-2-3-4---3-2---")[(i + len(n)) % 3])
        if i >= 4 or n == "静か2": SL.bar(b, "D---------------", G2.low_shape(simple(S.chords[b]), with_third=True))
        if i >= 4: drum(b, "rim" if n != "静か2" else "laid", i, fill="lin4" if last else None)
        bwalk(b, *BWQ[i % 4])
    elif n == "止まる":                                                   # 伴奏は全部止まる（歌だけ）
        pass
    elif n.startswith("B"):
        if n == "B1":                                                     # B1: はじめは右のギターだけ、だんだん全員
            k = "half" if i < 4 else "rock"; loud(b, n, i, L, k, G8[i % 4], G8R[i % 4], bpat=(BW4 if i < 4 else BW8)[i % 4], crash_at=(4,), left=i >= 4)
        elif n == "B2":                                                   # B2: 2ビートで走る（後半はライド）
            loud(b, n, i, L, "two" if i < 8 else "ride", G8[i % 4], G8R[(i + 2) % 4], bpat=BW8[i % 6], crash_at=(0, 8), splash=i % 4 == 1)
        else:                                                             # B3: いちばん強い。3・3・2 → 2ビート
            loud(b, n, i, L, "tres" if i < 8 else "two", TRES[i % 2] if i < 8 else G8[i % 4], G8R[i % 4], fl=16 if i < 8 else 8, bpat=BW8[(i + 3) % 6], crash_at=(0, 8, 12), splash=i % 2 == 1)
    elif n in ("サビ2", "サビ3"):                                          # 半分の速さのサビ: のばして後ろでかき鳴らす
        loud(b, n, i, L, "half", HALF[i % 2], HALF[(i + 1) % 2], bpat=BW4[i % 4], crash_at=(0, 8) if n == "サビ2" else (0, 4))
    elif n == "本音":                                                     # ヘ長調の本音: 前半はほどいた和音とライド、後半は全員（強すぎない）
        if i < 8:
            garp(b, ("0-1-2-3-2-1-2-3-", "0-2-1-3-2-4-3-1-")[i % 2]); SL.bar(b, "D---------------", G2.low_shape(simple(S.chords[b]), with_third=True))
            drum(b, "rim", i, fill="lin4" if i == 7 else None); bwalk(b, *BW4[i % 4])
        else:
            loud(b, n, i, L, "rock", G8[i % 4], G8R[i % 4], bpat=BW8[i % 6], crash_at=(8,))
    elif n == "A2":                                                       # 終わり: 楽器がだんだん抜ける（左ギター → ドラム → 右ギター）。最後はベースだけ
        if i < 2: drum(b, "laid", i); gtr(b, "D-------D-u-d-u-", "D---d-U-D-u-d-U-"); bwalk(b, *BW4[i])
        elif i < 4: drum(b, "rim", i); garp(b, "0-1-2-3-2-1-2-3-"); bwalk(b, *BWQ[i])
        elif i == 4: SR.bar(b, "D---------------", G2.low_shape(simple(S.chords[b]), with_third=True)); bwalk(b, "x-------x-------", "0 4")
        else: bmel(b, ("3:0.5 5:0.5 1':1 7:0.5 5:0.5 6:1", "3:1 2:1 1:2")[i - 5])        # ベースだけ（ひとりの部屋）
SL.end(S.nb); SR.end(S.nb)
S.fade_out = 0
S.desc = ("仮: 重音テト（クリア）の邦ロック（スリーピース。ギター2本・指弾きのベース・ドラムだけ。170・ニ長調・約4分28秒）。コンセプトは優しい嘘。"
          "遠くへ行くきみに「だいじょうぶ」と笑う。ギターは和音、ベースが旋律、ドラムはテクニカルなフィル。伴奏が全部止まって歌だけが「だいじょうぶ」と言う1小節がある。"
          "形はくじ（form_dice.py・種 1701）。最後は楽器が抜けてベースだけ残る。自作")
finish(S, LY, V, 0, flat=True)

from vt3x_lib import load, save, final_gain, backing, remark, std_mark, vocal_polish, voice_by_scene, sing_ends
path = sys.argv[1]
js = load(path); print("  ギターの強さ:", SL.velocity(js) + SR.velocity(js)); save(path, js)
final_gain(path, {"静か1": 2.5, "静か3": 2.5, "静か2": 1.5, "A1": 1.0, "本音": 1.0, "A2": 2.0})
if VOCAL:
    backing(path, 0.9)
    remark(path, S, std_mark(("chorus",)))
    remark(path, S, lambda x: x["mark"].replace("!", "").replace("?", ""))
    # 人間っぽく: しゃくりを少し深く、のばした音の後ろにビブラート、句の終わりの余韻と音程のゆれを人の歌に近く
    vocal_polish(path, S, {"verse": 10, "bridge": 12, "pre": 12, "chorus": 18, "outro": 10, "break": 6, "drop": 8, "solo": 8}, scoop=0.16, slash=0.4, vib_min_beats=1.5, vib_start=0.4, auto=0.55, breaths=0.0)
    voice_by_scene(path, S, {}, default="clear")
    sing_ends(path, S, human=0.55)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
js = load(path); drum_center(js); js["human"] = 0.4; js["guitarWobble"] = False; js["diGuitar"] = "emily"; js["swing16"] = 0.0; js["grooveFeel"] = "tight"
js.setdefault("drumMix", {}).setdefault("kick", {})["level"] = 0.85
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
