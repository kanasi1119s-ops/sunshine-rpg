# U17-02「うろこ色のパフェ」（仮）Scale-Colored Parfait — NIKKE のティアの曲（名前・ゲームの言葉は歌詞に入れない）。
# 2026-12-17 人間「NIKKE、ティファとマルチャーナさん情報をください」→「眠れない辞書要素にkawaiiフューチャーベースとヒップホップ混ぜましょうか。」→ 1人1曲 → 歌詞と表を見せて「良い。」
#   甘いものと爬虫類が大好きで、いつか本物の竜に会って願いごとをしたい女の子。忘れものは多いけど、大事なものは忘れない。
#   （歌詞の「ポケット」「ずっと」「いっしょに」は「っ」が入るので「かばんの中に」「いつも」「手をとり」に直した）
# 眠れない辞書の形とバンド（左右のクリーンギター・指弾きのベース・ピアノ）＋ 自作の Kawaii（トイピアノ・声の切れはし「な」・流れ星・曲がって入る和音・鼻歌のような主役）
#   ＋ ヒップホップ（ラップの A はブーンバップ: キックが付点ではずみ、スネアにゴースト）。サビは辞書のまっすぐな8ビート。
# 96・変ニ長調・104小節（約4分20秒）。竜が出る所だけ、調の外の和音（A）。
# この曲だけの音（自作 kfbParfaitFx）: ①スプーンとグラス・お皿（始まり）②竜の声（登るの最後）③ろうそくを吹き消す息（終わり）
# 始まり: スプーンの「チン・トン」だけ → 4小節めで全員。終わり: 全員が止まり、歌の「せえの」→ 吹き消す息 → トイピアノの和音ひとつ。
from kp10_lib import *
import gtr2_lib as G2
import nikke_tone as NT
import os as _os, sys as _sys, re as _re, copy as _copy
VOCAL = _os.environ.get("VB_VOCAL") == "1"
PREVIEW = _os.environ.get("PREVIEW", "")
BPM = 96

S = Song("99", "u17-02-tia-parfait", "うろこ色のパフェ（仮）", "Scale-Colored Parfait", BPM, 4, "Db", "major", "眠れない辞書 × Kawaii future bass × ヒップホップ（96・変ニ長調）")
NT.setup(S); S.flags += " --piano salamander"
KA = Key("Db", "major")
LOOP = ["Dbmaj9", "Bbm9", "Ebm9", "Ab13"]                                                            # ラップとドロップの4つの和音（回し続ける）
BB = ["Gbmaj7", "Fm7", "Ebm7", "Db/F", "Gbmaj7", "Fm7", "Ebm9", "Ab7sus4"]
CHO = ["Gbmaj7", "Ab/Gb", "Fm7", "Bbm9", "Ebm9", "Fm7", "Gbmaj7", "A", "Gbmaj7", "Ab/C", "Dbmaj9", "Ab7sus4"]   # 8小節め: 竜が出る（調の外の A）
CH = [("前奏", "intro", LOOP * 2), ("A1", "pre", LOOP * 2), ("B1", "verse", BB), ("サビ1", "chorus", CHO), ("ドロップ", "drop", LOOP * 2),
      ("A2", "pre", LOOP * 2), ("B2", "verse", ["Gbmaj7", "Fm7", "Ebm9", "Ab7sus4"]), ("サビ2", "chorus", CHO), ("落ち", "bridge", BB),
      ("登る", "pre", ["Gbmaj7", "Ab/Gb", "Fm7", "Bbm7", "Ebm9", "Cm7b5", "Fm7", "A"]),
      ("ラスサビ", "chorus", CHO + ["Gbmaj7", "Ab/Gb", "Ebm9", "Ab7sus4"]), ("終わり", "outro", ["Dbmaj9", "Dbmaj9", "Dbmaj9", "Dbmaj9"])]
if PREVIEW: CH = [c for c in CH if c[0] in PREVIEW.split(",")]
SC = [c[0] for c in CH]
for n_, k_, c_ in CH: S.scene(n_, len(c_), k_, c_)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.24; S.plain_scenes = tuple(SC); S.keep_vocal_notes = True
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16

# ================= 歌（1＝D♭4。A3〜E5。テトの下の限りは A3） =================
# 歌わせる文字: 助詞の「は」「へ」は、発音どおり「わ」「え」と書く
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)
SG = Singer(S, KA, V, LY, oct=4); R_ = ("R", "", "")
class _Flow:
    """歌詞を、旋律の休み（0.45拍以上）で区切り直して渡す"""
    def __init__(self, LY): self.LY = LY
    def flow(self, bars, ml, text, tag=""):
        ks = [k for p_ in text.split("/") for k in morae(p_)]; out = []; cur = []; k = 0; end = None
        for b, line in zip(bars, ml):
            t = b * S.beats
            for x in line.split():
                L_ = float(x.split(":")[1])
                if not x.startswith("R"):
                    if end is not None and t - end >= 0.45 and cur: out.append("".join(cur)); cur = []
                    cur.append(ks[k] if k < len(ks) else "あ"); k += 1; end = t + L_
                t += L_
        if cur: out.append("".join(cur))
        assert k == len(ks), (tag, k, len(ks))
        self.LY.flow(bars, ml, "/".join(out), tag)
SG.LY = _Flow(LY)
_sing = SG.sing
SG.sing = lambda name, rows, start=0: _sing(name, rows, start) if name in SC else None
# ラップ: 和音ごとに 2〜3 の音だけで刻む（話すように）。句の頭は高め、句の終わりは下りる
RT = {"Dbmaj9": ("3", "5", "1"), "Bbm9": ("1", "3", "6,"), "Ebm9": ("2", "4", "6,"), "Ab13": ("7,", "2", "5"), "Gbmaj7": ("4", "6", "3"), "Ab/Gb": ("5", "3", "1"),
      "Fm7": ("3", "5", "1"), "Bbm7": ("1", "3", "6,"), "Cm7b5": ("2", "4", "7,"), "A": ("1", "#2", "b6,")}
def rap(name, rows):
    """rows: [(16マスの型, 歌詞)]。音は、その小節の和音の 2〜3 音から、はずむように選ぶ（同じ並びにならないよう小節ごとにずらす）"""
    if name not in SC: return
    bars = S.sc(name); out = []
    for j, (pat, ly) in enumerate(rows):
        if pat == "R": out.append(R_); continue
        a, b_, c = RT[S.chords[bars[j]]]; n = pat.count("x"); seq = []
        for k in range(n):
            if k == n - 1: seq.append(c)                                        # 句の終わり: 下りる
            elif (k + j) % 5 == 2 or (k + j) % 7 == 4: seq.append(b_)            # ところどころ上へ
            else: seq.append(a)
        out.append((pat, " ".join(seq), ly))
    _sing(name, out)
rap("A1", [("xxxxxx.xxxxxxxx.", "さんじになればかねよりさきに"), ("x.xxx.xxxxx.x-x.", "なるのわわたしのおなか"), ("xxxxxx.xxxxxxxx.", "いちごのやまをすくうてつきわ"), ("x.x.x.x.x.x.x-..", "だれよりまじめ"),
           ("xxxxxx.xxxxxxx..", "しかられてもへいきなかおで"), ("xxxxxxxx.xxxxxxx", "つくえのしたにわとかげのえほん"), ("xxx.xxxx.xxxxx..", "いつかあいたいほんものの"), ("xxxxxx.xxxxx-x--", "そらをおおうおおきなりゅう")])
SG.sing("B1", [("..x.x.x.x.x.x.x.", "3 4 5 5 4 3 4", "わすれものなら"), ("x.x.x---x-x-----", "5 4 3 3 1", "きょうもみつ"), ("x.x.x.x.x.x.x.x.", "4 4 4 5 6 5 4 2", "あのこのためいき"), ("x.x.x.x.x.x-----", "3 3 4 3 1 1", "きこえるけど"),
               ("..x.x.x.x.x.x.x.", "3 4 5 6 5 4 5", "かばんのなかに"), ("x.x.x---x-x-----", "6 5 3 3 1", "かくしてる"), ("x.x.x.x.x.x.x---", "2 4 6 1' 6 4 6", "きらきらひかる"), ("x.x.x.x.x-x-----", "5 5 4 4 2 1", "ねがいのたね")])
CHOROWS = [("x-x-..x.x.x.x.x.", "5 1' 6 5 4 5 6", "ねえりゅうにあえ"), ("x.x---x.x.x.xxx-", "5 6 5 4 3 4 3 1", "たらなにをいおう"), ("..x.x.x.x.x.x---", "3 4 5 5 6 5", "あまいゆめを"), ("x.x.x...x.x.x.x-", "6 1' 6 5 6 1' 1'", "ひとつちょうだい"),
           ("x.x.x.x.x-------", "6 1' 2' 1' 6", "ふわふわの"), ("..x.x.x.x.x.x---", "5 6 5 3 1 3", "くもをこえて"), ("x.x.x.x.x.x.x---", "3 4 5 6 1' 2' 1'", "おをふるほしに"), ("x.x.x.x.x-------", "1' 1' #2' 1' b6", "とびのろう"),
           ("x.x.x.x...x.x.x.", "5 6 5 4 3 4 5", "ねがいわあまく"), ("x.x.x.x.x.x-----", "5 7 1' 7 5 5", "ておおきくて"), ("..x.x.x.x.x.x---", "3 3 5 3 2 1", "くちにしたら"), ("x.x.x.x.x-x-----", "2 3 2 1 7, 1", "とけちゃいそう")]
SG.sing("サビ1", CHOROWS); SG.sing("サビ2", CHOROWS)
rap("A2", [("xxxxxxxxx.xxxxxx", "かめれおんみたいにいろをかえて"), ("xxxxxxx.xxxxxxx.", "かくれんぼならまけたことない"), ("xxxxx.xx.xxxxx..", "せんせいのめもすりぬけて"), ("xxxxxxxx.xxxxxxx", "おくじょうでたべるひみつのおやつ"),
           ("xxxxxxx.xxxxxxx.", "とかげのこにわなまえをつけた"), ("xxxxxxx..xxxxxx.", "みずをかえるのわすれないよ"), ("xxxxxxx..xxxxx..", "だいじなものわわすれない"), ("xxxxx.xxx.xxxxxx", "それだけわほんとしんじていて")])
SG.sing("B2", [("..x.x.x.x.x.x.x.", "3 4 5 5 4 3 4", "みんなわわらう"), ("x.x.x.x.x.x.x---", "5 4 3 3 1 3 5", "こどものゆめと"), ("x.x.x.x.x.x.x---", "6 6 1' 6 4 2 4", "それでもほしわ"), ("x.x.x.x.x-x-----", "5 5 4 5 2 1", "きえないまま")])
SG.sing("落ち", [("..x.x.x.x.x.x.x.", "6, 1 2 3 2 1 2", "ろうそくのひを"), ("x---x.x.x.x-----", "3 2 1 1 7,", "みつめてる"), ("x.x.x---x.x.x---", "1 2 3 2 3 4", "ひとつふたつ"), ("x.x.x.x.x-------", "5 4 3 2 1", "かぞえたら"),
                 ("..x.x.x.x.x.x.x.", "3 4 5 5 4 3 4", "あのこのぶんも"), ("x.x.x.x.x-------", "5 6 5 4 3", "ねがうんだ"), ("x.x.x.x.x.x.x---", "2 2 4 6 5 4 2", "ふたりでいつも"), ("x.x.x.x.x.x.x---", "1 2 3 2 1 7, 1", "わらえるように")])
rap("登る", [("xxxxxx.xxxxxxx..", "めをとじてもまぶたのうらで"), ("xxxxxxx.xxxxxxx.", "きんいろのめがこちらをみてる"), ("xxxxxxxx.xxxxxx.", "おかしのいえよりたかいばしょえ"), ("xxxxxxx.xxxxxxx.", "おおきなはねのかぜをかんじて"),
            ("xxxxxxx..xxxxx..", "てをのばしたらとどきそう"), ("xxxxxxxx..xxxx..", "ねがいわひとつじゃたりない"), ("xxx.xxxxxxxxxx..", "だからふたつみつよついつつ"), ("xxxxxxx.xxxxxxx.", "ぜんぶまとめてそらにかかげて")])
SG.sing("ラスサビ", CHOROWS + [("x-x-..x.x.x.x.x.", "5 1' 6 5 4 5 6", "ねえりゅうにあえ"), ("x.x.x.x.x.x.xxx-", "5 6 5 4 3 4 5 3 2", "たらせなかにのせて"),
                               ("x.x.x.x.x.x.x.x.", "4 4 4 5 6 5 4 2", "あのこのてをとり"), ("x.x.x.x.x-x-----", "3 2 1 2 7, 1", "つれていこう")])
SG.sing("終わり", [R_, ("....x.x.x-......", "5 5 1'", "せえの"), R_, R_])
assert not SG.BAD, SG.BAD

# ================= 楽器 =================
PL = lambda mix, size, hp=160, wide=0.4: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": wide}]
NEW = lambda role, patch, gain, pan=0.0, fx=None, **k: S.track(role, "lead", patch=patch, volume=0.15, gainDb=gain, pan=pan, reverb=0.0, noRestrike=True, fx=fx if fx is not None else PL(0.26, 2.6), **k)
BEND = [NEW(f"曲がって入る和音{i + 1}", "kfbKawaiiBend", 0, (-0.3, 0.3, -0.15, 0.15)[i], PL(0.3, 3.0, 180, 0.5), duck=0.15, humanTiming=0.0) for i in range(4)]
CHD = [NEW(f"きらきらした広い和音{i + 1}", "kfbKawaiiChord", -2, (0.25, -0.25, 0.1, -0.1)[i], PL(0.26, 2.6, 200, 0.5), duck=0.2, humanTiming=0.0) for i in range(4)]
TOY = [NEW(f"トイピアノ{i + 1}", "kfbKawaiiToyPiano", 0, (0.2, 0.25, 0.3)[i], PL(0.22, 2.2, 250, 0.3)) for i in range(3)]       # 1＝旋律・2と3＝和音
HUM = NEW("鼻歌のような主役", "kfbKawaiiHum", 1, -0.05, PL(0.3, 3.0, 200, 0.5), humanTiming=0.3)
CHOP = NEW("声の切れはし「な」", "kfbKawaiiChopNa", 3, -0.15, PL(0.3, 2.8, 220))
STAR = NEW("流れ星", "kfbKawaiiStar", 1, 0.0, PL(0.34, 3.2, 400, 0.6))
SUB = NEW("サブベース", "kfbKawaiiSub", 0, 0.0, [], humanTiming=0.3)
FX = NEW("効果音（スプーン・竜の声・ろうそく）", "kfbParfaitFx", 0, 0.0, [{"type": "plate", "mix": 0.16, "size": 2.2, "tone": 0.0, "predelay": 10, "lowcut": 250}], humanTiming=0.0, keepBreak=True)
BASS = NT.bass(S)
KL, KR = NT.piano(S)                                                                # 辞書の、目立たないピアノ
GL, GR = NT.guitars(S)                                                              # 辞書のクリーン（crystal）: 左＝和音・右＝分散和音
SL, SR = G2.Strummer(GL, S, 1721), G2.Strummer(GR, S, 1722)
VEL = {"X": 110, "x": 72, "o": 46, "R": 100, "r": 66}                                # 強い段・中の段・弱い段（docs/sound/layering-techniques.md「強さの数字と段」）
GLASS, DISH, ROAR, BLOW = "C4", "D4", "E4", "F4"


def vg(pat, pitch_of):
    assert len(pat) == 16, pat; out = []; i = 0
    while i < 16:
        c = pat[i]; L = 1
        if c in VEL:
            while i + L < 16 and pat[i + L] == "-": L += 1
            out.append(f"{N(pitch_of(i))}:{L * 0.25:g}%{VEL[c]}"); i += L
        else:
            while i + L < 16 and pat[i + L] not in VEL: L += 1
            out.append(f"R:{L * 0.25:g}"); i += L
    return " ".join(out)
def chord(tracks, b, pat, center):
    n = len(tracks); va = sorted(voice(S.chords[b], center, n))
    for j, t in enumerate(tracks): t.bar(b, vg(pat, lambda i, j=j: va[j]))
def bass_pc(ch): return PCX[ch.split("/")[1]] if "/" in ch else PCX[root(ch)]
def low(b, lo): return lo + ((bass_pc(S.chords[b]) - lo) % 12)
def sub(b, pat, lo=31): SUB.bar(b, vg(pat, lambda i: low(b, lo) + (12 if pat[i] in "Rr" else 0)))
BR = ("X-----x---o-f-a-", "X--x--o---x-f---", "X-----f-o-x---a-", "X--x--x-o---f-a-")       # ブーンバップのベース（付点ではずむ。o＝オクターブ上・f＝5度・a＝次の根音の半音下）
BC = ("X-x-x-x-x-x-x-x-", "X-x-o-x-x-x-f-a-", "X-x-x-f-o-x-x-x-", "X-x-o-x-f-x-x-a-")        # サビのベース（辞書のまっすぐな8分）
def bl(b, pat, lo=31):
    ch = S.chords[b]; r = low(b, lo); nx = low(min(b + 1, S.nb - 1), lo); fifth = r + 12 if "/" in ch else r + (6 if "b5" in ch else 7)
    pit = {"x": r, "o": r + 12, "f": fifth, "a": fifth if nx == r else nx - 1}
    BASS.bar(b, grid("".join("X" if c in "XOFA" else "x" if c in "xofa" else c for c in pat), lambda i: pit[pat[i].lower()]))
def mv(line, oct=4, vel=72):
    toks = line.split(); marks = [("!" if t.endswith("!") else "?" if t.endswith("?") else "") for t in toks]
    out = KA.mel(" ".join(t.rstrip("!?") for t in toks), oct=oct).split(); assert len(out) == len(toks), line
    assert abs(sum(float(t.split(":")[1]) for t in out) - 4) < 1e-6, line
    return " ".join(t if t.startswith("R") else f"{t}%{110 if m == '!' else 46 if m == '?' else vel}" for t, m in zip(out, marks))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def sh_open(b):
    c = simple(S.chords[b]); return G2.open_shape(c) or G2.low_shape(c, with_third=True)
def clean(b, pat, fe=8): SL.bar(b, pat, sh_open(b), feel=fe)
ARP = ("0-2-1-3-2-4-3-1-", "0---3-2-4---1-3-", "1-3-0-2-4---3-1-", "0-3-2---4-3-1---")
def arp(b, k): SR.arp(b, ARP[k % 4], sh_open(b))
def pn(tr, b, items):
    out = []; pos = 0
    for i, L, nm, v in items:
        assert i >= pos and i + L <= 16, items
        if i > pos: out.append(f"R:{(i - pos) * 0.25:g}")
        out.append(f"{nm}:{L * 0.25:g}%{v}"); pos = i + L
    if pos < 16: out.append(f"R:{(16 - pos) * 0.25:g}")
    tr.bar(b, " ".join(out))
def piano(b, rs=((0, 8), (8, 8)), v=56):
    """辞書のピアノ（目立たない）: 右手の和音を2つ置いて、のばす"""
    va = sorted(voice(S.chords[b], 66, 3))
    for j in range(3): pn(KR[j], b, [(i_, L_, N(va[j]), v - 4 * k) for k, (i_, L_) in enumerate(rs)])
    pn(KL, b, [(0, 16, N(low(b, 43)), v + 6)])                       # 左手はベースより上（低音を重ねない）
def toy(b, line, v=72): TOY[0].bar(b, mv(line, 5, v))
def toych(b, pat, center=72):
    va = sorted(voice(S.chords[b], center, 2))
    for j in range(2): TOY[1 + j].bar(b, vg(pat, lambda i, j=j: va[j]))
def fx(b, at, key, L, vel): FX.ev.append((b * 4 + at, L, f"{key}:{L:g}%{vel}"))
CRASH = lambda b: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))

# ドラム: ラップはブーンバップ（キックが付点ではずむ・スネアにゴースト）／サビは辞書のまっすぐな8ビート（ハイハットの8分・ライドで刻む小節もある）
KB = ("X......x..X.....", "X.....x...X..x..", "X......x..X.....", "X..x......X..x..")
SB = ("....X.......X...", "....X..o....X...", "....X.......X..o", "....X..o....X.o.")
HB = ("x.xxx.x.x.xxx.x.", "x.x.x.xxx.x.x.x.", "x.xxx.x.x.x.x.x.", "x.x.x.xxx.x.x.O.")
KC = ("X.....X.X...X...", "X.....X.X.....x.", "X.....X.X...X...", "X...X...X..X..x.")
SC_ = ("....X.......X...", "....X.......X...", "....X.......X...", "....X.......X.xX")
HC = ("x.x.x.x.x.x.x.x.", "x.x.x.x.x.x.x.x.", "x.x.x.x.x.x.x.x.", "x.x.x.x.x.x.O...")
# 前奏・間のトイピアノのフック（休みから入って、高い音を1つ強く）
HOOK = ["R:0.5 5:0.5 1':0.5 3':0.5! 2':0.5 1':0.5 6:1", "R:0.5 6:0.5 1':0.5 2':0.5! 1':0.5 6:0.5 5:1", "R:0.5 4:0.5 6:0.5 1':0.5! 2':1 1':1", "5:1 R:0.5 5:0.5 7:0.5 2':0.5! 1':1"]
CHOPS = ["R:0.5 5:0.5 5:0.5 1':0.5! R:2", "R:1 3:0.5 5:0.5! R:2", "R:0.5 4:0.5 4:0.5 6:0.5! R:1 1':0.5 6:0.5", "5:0.5! R:0.5 5:0.5 2':0.5! R:2"]

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "前奏":                                                    # スプーンの「チン・トン」だけ → 4小節めの頭で全員（ブーンバップ）
        if i < 3:
            FX.bar(b, f"{GLASS}:1%{(60, 72, 84)[i]} R:0.5 {DISH}:0.5%60 {GLASS}:1%{(66, 78, 90)[i]} {DISH}:0.5%58 R:0.5")
            if i == 2: D.set(b, NO, "............o.oX", NO)
        else:
            j = i - 3; D.set(b, KB[j % 4], SB[j % 4], HB[j % 4]); bl(b, BR[j % 4]); sub(b, "x---------------"); toy(b, HOOK[j % 4], 80)
            toych(b, "x-------x-------"); arp(b, j)
            if j == 0: CRASH(b); STAR.bar(b, "D6:2%110 R:2")
            if last: FX.bar(b, f"R:3 {GLASS}:1%96")
    elif n in ("A1", "A2"):                                           # ラップ: ブーンバップのドラム・はずむベース・ギターの分散和音・ピアノは小さく
        D.set(b, KB[i % 4], SB[i % 4], HB[i % 4]); bl(b, BR[i % 4]); arp(b, i)
        if i % 2 == 0: piano(b, ((0, 12),), 50)
        if n == "A2" and i in (1, 5): CHOP.bar(b, mv("R:3 5:0.5 1':0.5!", 4, 72))
        if i == 3: toych(b, "....x-......x---")
        if last: put_bar(D, b, dict(k="X.......X.......", s="....X.....X.XXXX", h="x.x.x.x.........", t=NO, c=NO))
    elif n in ("B1", "B2", "落ち"):                                   # B: ドラムが軽くなり、ギターの和音とピアノで、歌を前に。落ちはトイピアノと歌だけに近い
        if n == "落ち":
            toych(b, "x---------------" if i % 2 == 0 else "x-------x-------", 70); piano(b, ((0, 16),), 44) if i >= 4 else None
            if i >= 4: sub(b, "x---------------")
            if i == 7: D.set(b, NO, "........o.o.x.xX", NO)
            if i == 0: fx(b, 0, GLASS, 2, 50)
        else:
            clean(b, ("D-----u-d---d-u-", "D---d-u---u-d---")[i % 2]); piano(b); bl(b, "X-------x---x---" if i % 2 == 0 else "X-----x-x---o---")
            D.set(b, "X.......X.......", "....X.......X...", "..x...x...x...x.")
            if last: put_bar(D, b, dict(k="X.......X.......", s="....X...X.X.XXXX", h="x.x.x.x.........", t="..........12.3.4" if n == "B1" else NO, c=NO)); STAR.bar(b, "R:2 G6:2%72")
    elif n in ("サビ1", "サビ2", "ラスサビ"):                          # サビ: 辞書のまっすぐな8ビート・左右のギター・曲がって入る和音・トイピアノの和音
        D.set(b, KC[i % 4], SC_[i % 4], HC[i % 4])
        if i >= 8: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=NO, t=NO, c=("c" if i % 4 == 0 else "r") + ".r.r.r.r.r.r.r.r"[1:]))   # 後半はライドで刻む
        elif i % 4 == 0: CRASH(b)
        clean(b, ("D-D-D-DuD-D-D-Du", "D-D-D-D-D-D-DuD-")[i % 2], fe=16); arp(b, i); bl(b, BC[i % 4]); sub(b, "X---------------")
        chord(BEND, b, "X-------X-------", 64); piano(b, ((0, 8), (8, 8)), 54)
        if S.chords[b] == "A":                                           # 竜が出る: 流れ星と、きらきらの和音
            STAR.bar(b, "D6:2%110 G6:2%110"); chord(CHD, b, "X---------------", 69)
        if n == "ラスサビ" and i >= 12: chord(CHD, b, "x--x--x-x--x--x-", 69)
        if i == 11 and n != "ラスサビ": put_bar(D, b, dict(k="X...X...X.......", s="....X...X.X.....", h="x.x.x.x.........", t="..........12.3.4", c=NO))
    elif n == "ドロップ":                                              # Kawaii のドロップ: 声の切れはし・曲がって入る和音・鼻歌の主役（トイピアノのフックを1オクターブ下で）
        D.set(b, ("X.....X.X.....x.", "X.....X...X.....")[i % 2], SB[i % 4], HB[(i + 1) % 4]); sub(b, ("X-----x---x-----", "X---------x--x--")[i % 2]); bl(b, BR[(i + 2) % 4])
        chord(BEND, b, "X-----X---x-----" if i % 2 == 0 else "X---------X-----", 64); chord(CHD, b, ("X--X--X-..x-X---", "X--X--X-x--X--x-")[i % 2], 69)
        CHOP.bar(b, mv(CHOPS[i % 4], 4, 72))
        if i >= 4: HUM.bar(b, mv(HOOK[i % 4].replace("!", ""), 4, 72))
        if i == 0: CRASH(b); STAR.bar(b, "D6:2%110 R:2")
        if last: put_bar(D, b, dict(k="X...X...X.......", s="....X...X.X.XXXX", h="x.x.x.x.........", t=NO, c=NO))
    elif n == "登る":                                                  # ラップで一気に登る: ベースが上がる・ドラムが細かくなる。最後は竜の声
        D.set(b, KB[i % 4] if i < 4 else KC[i % 4], SB[i % 4] if i < 6 else ("....X...X...X.X.", "x.x.x.x.X.X.XXXX")[i - 6], HB[i % 4] if i < 4 else "x.x.x.x.x.x.x.x.")
        bl(b, BR[i % 4] if i < 4 else BC[i % 4]); arp(b, i); chord(BEND, b, "x---------------" if i < 4 else "X-------X-------", 64)
        if i >= 4: clean(b, "D-D-D-D-D-D-D-D-", fe=16)
        if i == 7: FX.bar(b, f"{ROAR}:4%104"); STAR.bar(b, "R:2 G6:2%110")
    elif n == "終わり":                                                 # 全員が1打で止まる →「せえの」→ ろうそくを吹き消す → トイピアノの和音ひとつ
        if i == 0: put_bar(D, b, dict(k="X...............", s="X...............", h=NO, t=NO, c="c..............."));  bl(b, "X---------------"); chord(BEND, b, "X-----------....", 64); clean(b, "D---------------")
        if i == 2: FX.bar(b, f"{BLOW}:2%96 R:2")
        if i == 3: toych(b, "x---------------", 72); toy(b, "1':4", 72)
FXB_END = None
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.fade_out = 0
S.desc = ("仮: NIKKE のティアの曲（名前・ゲームの言葉は歌詞に入れない）。眠れない辞書の形とバンド × 自作の Kawaii future bass × ヒップホップ（ブーンバップのラップ）。96・変ニ長調。"
          "スプーンとグラスの音だけで始まり、ろうそくを吹き消す息とトイピアノの和音で終わる。竜が出る所だけ調の外の和音（A）。効果音（スプーン・竜の声・ろうそく）は自作")
finish(S, LY, V, 0, flat=True)

# ================= 仕上げ =================
from vt3x_lib import load, save, backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony, TETO_VOICES
path = _sys.argv[1]
js = load(path)
def _vel_safe(st, js):
    for s_, tr in enumerate(st.tr):
        want = [v for _, v in sorted(st.vel[s_], key=lambda x: x[0])]
        for p_ in js["parts"]:
            if p_.get("role") != tr.role or not want: continue
            nn = [t for t in p_["notes"].split() if not t.startswith("R") and "%" not in t]
            if len(nn) != len(want): print(f"  強さを付けなかった弦: {tr.role}（{len(nn)} 音 / {len(want)}）"); continue
            out, k = [], 0
            for t in p_["notes"].split():
                if t.startswith("R") or "%" in t: out.append(t); continue
                out.append(f"{t}%{want[k]}"); k += 1
            p_["notes"] = " ".join(out)
for _st in (SL, SR): _vel_safe(_st, js)
for s_ in js.get("sections", []):                                     # 場面の前の「1拍止め」（drop の前の stopBeat）はしない。フィルの最後の1拍を残す
    s_["from"] = "none"
save(path, js)
if VOCAL:
    backing(path, 0.9)
    def tune(x):                                                       # 調声（この曲用）: ラップは飾らずまっすぐ・短く。サビは頭をしゃくって、のばす音をゆらす
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", "").replace("/", ""); k = x["kind"]; L_ = x["len"]
        up = x["prev"] is not None and x["midi"] > x["prev"]
        if k == "pre": return mk + ("!" if x["head"] else "")
        if k == "verse":
            if x["head"]: mk += "/"
            if x["tail"] and L_ >= 0.75: mk += "~"
        elif k == "chorus":
            if x["head"]: mk += "/"
            if up and x["midi"] >= x["prev"] + 7: mk += "!/"                # 大きく跳ねる所を強く
            if L_ >= 1: mk += "~"
        elif k in ("bridge", "outro"):
            if L_ >= 1: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 8, "pre": 0, "chorus": 16, "bridge": 10, "outro": 0, "intro": 8, "drop": 8, "break": 8},
                 scoop=0.14, slash=0.4, vib_min_beats=1.0, vib_start=0.4, auto=0.45, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.06, "pre": -0.02, "chorus": 0.14, "bridge": -0.22, "outro": -0.1}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; bs = base[k_] + (0.04 if n_ == "ラスサビ" else 0)
            dyn += [[st, bs - 0.04], [st + 3, bs + 0.05], [st + 7.5, bs]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn
    js["vocalDouble"] = [{"from": b0 * S.beats, "to": (b0 + L_) * S.beats, "amount": 0.24} for n_, b0, L_, k_ in S.scenes if k_ == "chorus"]
    save(path, js)
    voice_by_scene(path, S, {}, default="cute")
    if "ラスサビ" in SC: harmony(path, S, [("ラスサビ", 12, 16, KA)], steps=2, vol=0.2)          # ラスサビの最後の2行だけ、3度下の声
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    # 声の3つ重ね（パンくずの星座と同じやり方）: キュートの本線に、同じ旋律のクリア（少し左）とウィスパー（少し右）を小さく重ねる
    main = js["vocals"][0]; new = []
    for v_, vol_, pan_, rate_, hp_ in (("clear", 0.36, -0.2, 5.4, 0.85), ("whisper", 0.3, 0.2, 5.9, 0.95)):
        lay = _copy.deepcopy(main); lay.update(_copy.deepcopy(TETO_VOICES[v_])); lay.update({"volume": vol_, "vibratoRate": rate_, "humanPitch": hp_, "breaths": 0.0, "reverb": 0.3, "pan": pan_}); new.append(lay)
    js["vocals"] = [main] + new + js["vocals"][1:]; main["reverb"] = 0.3
    print("  声の重ね: キュート（本線）＋クリア 0.36（左寄り）＋ウィスパー 0.3（右寄り）")
    save(path, js)
js = load(path); drum_center(js)
js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.1; js["grooveFeel"] = "laidback"; js["human"] = 0.4; js["lockToKick"] = True   # ブーンバップの、少しあと乗り・少し跳ねる
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if p_.get("patch") in ("kfbKawaiiSub",): p_["lockToKick"] = True
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
