# U17-03「赤ペンの子守歌」（仮）Red Pen Lullaby — NIKKE のマルチャーナの曲（名前・ゲームの言葉は歌詞に入れない）。
# 2026-12-17 人間「眠れない辞書要素にkawaiiフューチャーベースとヒップホップ混ぜましょうか。」→ 1人1曲 → 歌詞と表を見せて「良い。」
#   こわい先生と誤解されても、夜おそくまで生徒ひとりひとりを見ている人。保健室のように、泣きたい子をむかえる。
#   （歌詞の「出席」「ノート」「ベッド」「迷った」「結果」は「っ」「ー」が入るので「教室」「答案」「まくら」「迷えば」「背中で」に直した）
# 眠れない辞書の形とバンド（左右のクリーンギター・指弾きのベース・ピアノ）＋ 自作の Kawaii（オルゴールの子守歌のフック・はじく和音・きらきらした和音の刻み・曲がって入る和音・
#   声のようなリードの答え・間奏は鼻歌のシンセ・ベルとパッド・声のパッド・弾き方にこたえるエレピ。1音ずつ強い弱いを付ける）
#   ＋ lo-fi のヒップホップ（ラップの A は、ゆったり少し跳ねる16分・低くのびるベース・わざと入れるレコードのかすかなノイズ）。サビは辞書のまっすぐな8ビート。
# 84・嬰ト短調（サビはロ長調の和音）・102小節（約4分51秒）。
# この曲だけの音（自作 kfbTeacherFx）: ①ドローンの羽音 ②赤ペンの「キュッ」③保健室のカーテン ④あかりを消す「カチ」⑤ドローンが机に下りる
# 始まり: 羽音と赤ペン → エレピの和音 → 全員。終わり: 「おやすみなさい」→ ドローンが机に下りて羽音が止まる → あかりを消す「カチ」。
from kp10_lib import *
import gtr2_lib as G2
import nikke_tone as NT
import os as _os, sys as _sys, re as _re, copy as _copy
VOCAL = _os.environ.get("VB_VOCAL") == "1"
PREVIEW = _os.environ.get("PREVIEW", "")
BPM = 84

S = Song("99", "u17-03-marciana-redpen", "赤ペンの子守歌（仮）", "Red Pen Lullaby", BPM, 4, "G#", "minor", "眠れない辞書 × Kawaii future bass × lo-fi ヒップホップ（84・嬰ト短調）")
NT.setup(S); S.flags += " --piano salamander"
KA = Key("G#", "minor")
LOOP = ["G#m9", "Emaj9", "C#m9", "D#7"]
BB = ["Emaj7", "D#m7", "C#m9", "G#m/B", "Amaj7", "F#/A#", "C#m9", "F#7sus4"]       # 5小節め: 調の外の A（夜の灯り）
CHO = ["Bmaj7", "D#m7", "Emaj9", "F#/E", "D#m7", "G#m9", "C#m9", "F#7sus4", "Emaj7", "D#7", "G#m9", "F#7sus4"]
CH = [("前奏", "intro", LOOP + LOOP[:2]), ("A1", "pre", LOOP * 2), ("B1", "verse", BB), ("サビ1", "chorus", CHO), ("間奏", "drop", LOOP * 2),
      ("A2", "pre", LOOP * 2), ("B2", "verse", ["Emaj7", "D#m7", "C#m9", "F#7sus4"]), ("サビ2", "chorus", CHO), ("落ち", "bridge", BB),
      ("登る", "pre", ["C#m9", "D#m7", "Emaj7", "F#", "G#m9", "F#/A#", "Bmaj7", "D#7"]),
      ("ラスサビ", "chorus", CHO + ["Emaj7", "F#/E", "D#m7", "G#m9"]), ("終わり", "outro", ["G#m9", "Emaj9", "G#m9", "G#m9"])]
if PREVIEW: CH = [c for c in CH if c[0] in PREVIEW.split(",")]
SC = [c[0] for c in CH]
for n_, k_, c_ in CH: S.scene(n_, len(c_), k_, c_)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.22; S.plain_scenes = tuple(SC); S.keep_vocal_notes = True
D = S.drumkit(); LY = Lyrics(S); NO = "." * 16

# ================= 歌（1＝G#4。B3〜F#5。テトの音域は A3〜F#5） =================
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
# ラップ（講義のように落ち着いて）: 和音ごとに 2〜3 の音だけ。句の頭は高め、句の終わりは下りる
RT = {"G#m9": ("3", "5", "1"), "Emaj9": ("3", "6", "1"), "C#m9": ("4", "6", "3"), "D#7": ("5", "2", "5,"), "D#m7": ("5", "7", "4"), "Emaj7": ("3", "5", "1"),
      "F#": ("7,", "2", "4"), "F#/A#": ("7,", "2", "4"), "Bmaj7": ("3", "5", "7,")}
def rap(name, rows):
    if name not in SC: return
    bars = S.sc(name); out = []
    for j, (pat, ly) in enumerate(rows):
        if pat == "R": out.append(R_); continue
        a, b_, c = RT[S.chords[bars[j]]]; n = pat.count("x"); seq = []
        for k in range(n):
            if k == n - 1: seq.append(c)
            elif (k + j) % 5 == 2 or (k + j) % 7 == 4: seq.append(b_)
            else: seq.append(a)
        out.append((pat, " ".join(seq), ly))
    _sing(name, out)
rap("A1", [("xxxxxxx.xxxxxx..", "あさのきょうしつなまえをよぶ"), ("xxxxxxx.xxxxxx..", "へんじのこえでちょうしをよむ"), ("xxx.xxxx.xxxxxx.", "ねぐせあかいめふるえるゆび"), ("xxxxxxxx.xxxxxxx", "みのがさないのがわたしのしごと"),
           ("xxxxxxx.xxxxx...", "きびしいかおといわれても"), ("x.x.x.x-x-......", "かまわない"), ("xxxxxxxxx.xxxxxx", "きそくわおりじゃないかえりみちを"), ("x.x.x.x.x-x-----", "てらすあかり")])
SG.sing("B1", [("x.x.x.x.x.x.x.x.", "3 3 4 5 5 4 3 4", "とうあんのすみに"), ("x.x.x.x-x-------", "5 6 5 4 5", "あかいまる"), ("..x.x.x.x.x.x.x.", "4 4 3 4 6 5 4", "こわいせんせい"), ("x.x.x.x.x-------", "3 3 1 3 5", "そのうらで"),
               ("..x.x.x.x.x.x.x.", "4 4 6 4 b2 1 b2", "よるおそくまで"), ("x.x.x.x.x.x.x---", "2 2 4 2 7, 2 4", "あかりをつけて"), ("..x.x.x.x.x.x.x.", "4 3 4 6 5 4 3", "ひとりひとりの"), ("x.x.x.x.x-------", "4 3 2 3 3", "もじをよむ")])
CHOROWS = [("..x.x.x.x.x.x.x.", "5, 7, 1 3 3 2 3", "なきたいひにわ"), ("x.x.x.x.x-x-----", "5 4 3 4 5 5", "ここえおいで"), ("..x.x.x.x.x.x.x.", "5 6 7 6 5 3 5", "しろいまくらと"), ("x.x.x.x.x-x-----", "7 6 5 4 2 2", "あたたかいて"),
           ("..x.x.x.x.x.x.x.", "3 3 5 5 6 5 3", "きずのふかさわ"), ("x.x.x.x.x-x-----", "5 6 5 3 1 1", "きかないけど"), ("x.x.x.x.x.x.x---", "4 4 3 4 6 5 6", "いたみわちゃんと"), ("x.x.x.x.x-------", "7 6 5 4 4", "みえている"),
           ("..x.x.x.x.x.x.x.", "3 4 5 6 7 6 5", "わたしのこえが"), ("x.x.x.x.x-x-----", "4 4 5 2 5 5", "きびしくても"), ("x.x.x---x.x.x.x-", "5 5 3 1 3 5 7", "それわあなたを"), ("x.x.x.x.x-------", "6 5 4 3 4", "まもるおと")]
SG.sing("サビ1", CHOROWS); SG.sing("サビ2", CHOROWS)
rap("A2", [("xxxxxxx.xxxxxxx.", "ちいさなはおととなりでまわる"), ("xxxxxxx.xxxxxxxx", "しょるいをはこぶわたしのあいぼう"), ("xxxxxxx.xxxxxx..", "おなかにひかるちいさないし"), ("xxxx.xxx.xxxxxx.", "まよえばみちをさしてくれる"),
           ("xxxxxxx.xxxxxxx.", "ごかいされてもせつめいしない"), ("xxxxxxx.xxxxxx..", "せなかでみせるそれがりゅうぎ"), ("xxxxxxx.xxxxx...", "きょうかしょにないこたえまで"), ("xxxxxxx.xxxxxxx.", "いつかあなたがみつけるように")])
SG.sing("B2", [("..x.x.x.x.x.x.x.", "3 3 4 5 5 4 3", "そつぎょうのひに"), ("x.x.x.x.x.x.x---", "5 4 3 4 5 3 1", "なかないように"), ("x.x.x...x.x.x.x.", "4 4 3 4 6 5 4", "いまわきびしく"), ("x.x.x.x.x-------", "3 2 3 4 3", "わらわずに")])
SG.sing("落ち", [("..x.x.x.x.x.x...", "3 3 4 5 4 3", "だれもいない"), ("x.x.x.x.x.x.x---", "5 4 3 3 4 3 1", "よるのきょうしつ"), ("..x.x.x.x.x.x.x.", "4 4 3 4 6 5 4", "こくばんけして"), ("x.x.x.x.x-------", "3 3 1 3 5", "ひとりごと"),
                 ("x.x.x.x.x-------", "4 4 6 4 b2", "ほんとわね"), ("..x.x.x.x.x.x---", "2 2 4 7, 2 4", "あなたたちが"), ("x.x.x.x.x-------", "4 6 5 4 3", "だいすきで"), ("..x.x.x.x.x.x---", "4 3 2 4 3 4", "しかたないの")])
rap("登る", [("xxxxxx.xxxxxx...", "あかいまるもばつじるしも"), ("xxx.xxxx.xxxxx..", "ぜんぶあなたのあすのため"), ("xxxxxx.xxxxxx...", "きらわれてもいいといえば"), ("xxxxxxx.xxxxx...", "うそになるけどひかないわ"),
            ("xxxxxxx.xxxxxx..", "たおれそうならささえるから"), ("xxxxxxxx.xxxxxx.", "せなかわまかせてまえをむいて"), ("xxxxxxxx.xxxxx..", "じゅぎょうわおしまいここからわ"), ("xxxxxxx.xxxxxxx.", "せんせいじゃなくわたしのこえで")])
SG.sing("ラスサビ", CHOROWS + [("..x.x.x.x.x.x.x.", "3 3 4 5 5 6 7", "そつぎょうのひに"), ("x.x.x.x.x.x.x---", "7 6 5 6 5 3 5", "なくのわわたし"),
                               ("x.x.x.x.x.x.x.x.", "5 5 4 3 5 5 6 5", "それでもえがおで"), ("x.x.x.x.x.x.x---", "4 3 3 1 3 2 1", "おくりだすから")])
SG.sing("終わり", [("x.x.x.x.x.x.x---", "5 4 3 4 3 2 1", "おやすみなさい"), R_, R_, R_])
assert not SG.BAD, SG.BAD

# ================= 楽器 =================
PL = lambda mix, size, hp=160, wide=0.4: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": wide}]
NEW = lambda role, patch, gain, pan=0.0, fx=None, **k: S.track(role, "lead", patch=patch, volume=0.15, gainDb=gain, pan=pan, reverb=0.0, noRestrike=True, fx=fx if fx is not None else PL(0.26, 2.6), **k)
KEYS = [NEW(f"エレピ{i + 1}", "kfbLiveKeys", -1, (-0.15, 0.0, 0.15, 0.05)[i], PL(0.24, 2.4, 150, 0.4), humanTiming=0.5) for i in range(4)]     # 弾き方にこたえるエレピ（lo-fi の和音）
PADS = [NEW(f"ベルとパッド{i + 1}", "kfbKawaiiBellPad", -8, (-0.2, 0.2, 0.0)[i], PL(0.32, 3.2, 200, 0.6), humanTiming=0.0) for i in range(3)]
VOX = [NEW(f"声のパッド{i + 1}", "kfbKawaiiVoxPad", -6, (-0.25, 0.25)[i], PL(0.34, 3.4, 220, 0.7), humanTiming=0.0) for i in range(2)]
CEL = NEW("チェレスタ", "kfbKawaiiCelesta", -2, 0.2, PL(0.28, 2.8, 250))
SUB = NEW("サブベース", "kfbKawaiiSub", 0, 0.0, [], humanTiming=0.3)
# 2026-12-17 人間「赤ペンのシンセの使い方、新しシンセ導入する前に戻ってない。」→ 作り直し:
#   新しいシンセに役（曲の顔のフック・刻む和音・歌への答え・間奏の主役）を持たせ、1音ずつ強い弱いを付けて音色を変える
MBOX = NEW("オルゴール（子守歌のフック）", "kfbKawaiiMusicBox", 0, 0.15, PL(0.3, 3.0, 250, 0.4))
PLK = [NEW(f"はじく和音{i + 1}", "kfbLivePluck", -5, (-0.3, 0.3, 0.0)[i], PL(0.26, 2.6, 200, 0.5), humanTiming=0.3) for i in range(3)]
CHD = [NEW(f"きらきらした和音{i + 1}", "kfbKawaiiChord", -8, (0.25, -0.25, 0.1, -0.1)[i], PL(0.26, 2.6, 200, 0.5), duck=0.2, humanTiming=0.0) for i in range(4)]
BEND = [NEW(f"曲がって入る和音{i + 1}", "kfbKawaiiBend", -7, (-0.3, 0.3, -0.15, 0.15)[i], PL(0.3, 3.0, 180, 0.5), duck=0.15, humanTiming=0.0) for i in range(4)]
VOXL = NEW("声のようなリード（歌への答え）", "kfbLiveVox", -3, -0.12, PL(0.3, 3.0, 220, 0.4), humanTiming=0.3)
HUM = NEW("鼻歌のような主役（間奏）", "kfbKawaiiHum", 0, 0.05, PL(0.3, 3.0, 200, 0.5), humanTiming=0.3)
FX = NEW("効果音（羽音・赤ペン・カーテン・あかり）", "kfbTeacherFx", 0, 0.0, [{"type": "plate", "mix": 0.14, "size": 2.0, "tone": 0.0, "predelay": 10, "lowcut": 250}], humanTiming=0.0, keepBreak=True)
FX2 = NEW("効果音（羽音の2本め）", "kfbTeacherFx", 0, 0.04, [{"type": "plate", "mix": 0.14, "size": 2.0, "tone": 0.0, "predelay": 10, "lowcut": 250}], humanTiming=0.0, keepBreak=True)
BASS = NT.bass(S)
KL, KR = NT.piano(S)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 1731), G2.Strummer(GR, S, 1732)
FXT = lambda name, v, pn=0.0, rv=0.3: S.track(name, "guitar", patch="kawaiiFx", volume=v, pan=pn, reverb=rv, modulate=False)
FXB = FxBus([FXT("効果音の重ね1（上がる・当たる・下がる）", 0.05, 0.1, 0.3), FXT("効果音の重ね2（レコードのノイズ・きらめき）", 0.035, -0.15, 0.3)])
VEL = {"X": 110, "x": 72, "o": 46, "R": 100, "r": 66}
DRONE, PEN, CURTAIN, CLICK, LAND = "C4", "D4", "E4", "F4", "G4"

_J = [0]
def vg(pat, pitch_of):
    assert len(pat) == 16, pat; out = []; i = 0
    while i < 16:
        c = pat[i]; L = 1
        if c in VEL:
            while i + L < 16 and pat[i + L] == "-": L += 1
            _J[0] += 1; out.append(f"{N(pitch_of(i))}:{L * 0.25:g}%{max(30, min(120, VEL[c] + (_J[0] * 7 % 9 - 4) * 2))}"); i += L      # 1音ずつ少し強さをゆらす（弾き方にこたえるシンセの音色が変わる）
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
def fx(b, at, key, L, vel): FX.ev.append((b * 4 + at, L, f"{key}:{L:g}%{vel}"))
CRASH = lambda b: put_bar(D, b, dict(k=D.K[b], s=D.S[b], h=D.H[b], t=NO, c="c" + "." * 15))



def keys(b, rs=((0, 6), (6, 10)), v=60, center=64):
    """エレピ（lo-fi の和音）: 4つの音を少しずらして置き、のばす"""
    va = sorted(voice(S.chords[b], center, 4))
    for j in range(4): pn(KEYS[j], b, [(i_, L_, N(va[j]), v - 6 * k + (4 if j == 3 else 0)) for k, (i_, L_) in enumerate(rs)])
def drone(b, beats, vel=56, tr=None): (tr or FX).ev.append((b * 4, beats, f"{DRONE}:{beats:g}%{vel}"))
# ドラム: ラップは lo-fi（ゆったり・ゴースト多め・ハイハットは16分を少し跳ねる）／サビは辞書のまっすぐな8ビート
KL_ = ("X.........x.....", "X......x..x.....", "X.........x..x..", "X......x....x...")
SL_ = ("....X.......X...", "....X..o....X..o", "....X.......X...", "....X..o....X.o.")
HL_ = ("x.xox.xox.xox.xo", "x.xox.xox.xoxxxo", "x.xox.xox.xox.xo", "x.xox.xoxoxox.O.")
KC = ("X.......X.X.....", "X.......X.....x.", "X.......X.X.....", "X...X...X..X....")
SC_ = ("....X.......X...", "....X.......X...", "....X.......X...", "....X.......X.xX")
HC = ("x.x.x.x.x.x.x.x.", "x.x.x.x.x.x.x.x.", "x.x.x.x.x.x.x.x.", "x.x.x.x.x.x.O...")
BR = ("X-----x---o-----", "X-------f---a---", "X-----x---o-f---", "X-------x---a---")       # lo-fi のベース（まばら・のばす）
BC = ("X-x-x-x-x-x-x-x-", "X-x-o-x-x-x-f-a-", "X-x-x-f-o-x-x-x-", "X-x-o-x-f-x-x-a-")
# 間奏のチェレスタの旋律（休みから入って、上の音を1つ強く）
CELM = ["R:0.5 5:0.5 1':0.5 3':0.5! 2':1 1':1", "R:0.5 6:0.5 1':0.5 3':0.5! 2':0.5 1':0.5 5:1", "R:0.5 4:0.5 6:0.5 1':0.5! 7:1 6:1", "5:1.5 R:0.5 2:0.5 5:0.5 7:0.5! R:0.5"]

# 子守歌のフック（オルゴール）: 上から1段ずつ揺れながら下りる「ゆりかご」の形。4小節めは1つ止めて、休んでから答える。1＝G#4（高い所で尖らないように）
HK = ["1':0.75! 7:0.25 5:1 R:0.5 3:0.5? 5:1", "6:0.75! 5:0.25 3:1 R:0.5 1:0.5? 3:1", "4:0.75! 3:0.25 1:1 R:0.5 6,:0.5? 1:1", "2:1.5! R:0.5 5,:0.5? 2:0.5 5:1"]
# 間奏の主役（鼻歌のシンセ）: フックを長くのばして歌い直す形。1＝G#4
HKV = ["1':1.5! 7:0.5 5:1 3:1", "6:1.5! 5:0.5 3:1 1:1", "4:1! 3:0.5 1:0.5 R:0.5 6,:0.5? 1:1", "2:2! R:1 5,:0.5? 2:0.5"]
# サビで歌に答える（声のようなリード）: 歌がのばす2小節めのうしろだけ、3つの音で下りる。1＝G#4
VXA = ["R:4", "R:2.5 3':0.5? 2':0.5 1':0.5!", "R:4", "R:2.5 1':0.5? 7:0.5 5:0.5!"]
KP = ("X-----o-..x-o---", "x--o----X-----o-", "X-----o-..x---o-", "o-x-----X--o-o--")      # エレピ（ラップの下・lo-fi の刻み）
PP = ("......x.....o...", "....o.....x.o...", "......x...o.....", "..o.....x.....o.")      # はじく和音（ラップのすき間）
PCH = ("X--x--o-x--x--o-", "X--x--o-x-o-x---", "X--x--o-x--x--o-", "X--x--o-..x-X-o-")    # きらきらした和音（3・3・2・強い弱い）
def hook(b, k, oct=4, vel=72, tr=None): (tr or MBOX).bar(b, mv(HK[k % 4], oct, vel))
def keysp(b, pat, center=64): chord(KEYS, b, pat, center)

for b in range(S.nb):
    n, i, L, kind = S.scene_of(b); last = i == L - 1
    if n == "前奏":                                                    # 羽音と赤ペン（2小節）→ エレピとオルゴールのフック（2小節）→ 全員（6小節）
        if i == 0: drone(b, 24, 54); FX2.ev.append((b * 4 + 6, 0.5, f"{PEN}:0.5%86"))
        if i == 1: FX2.ev.append((b * 4 + 0.5, 0.5, f"{PEN}:0.5%80")); FX2.ev.append((b * 4 + 2.5, 0.5, f"{PEN}:0.5%92"))
        if i in (2, 3): keys(b, ((0, 16),), 52); hook(b, i - 2, 4, 60)
        if i >= 4:
            keysp(b, KP[i % 4]); hook(b, i, 4, 74 if i < 8 else 66)
            D.set(b, KL_[i % 4], SL_[i % 4], HL_[i % 4]); bl(b, BR[i % 4]); sub(b, "x---------------")
            if i % 2: chord(PLK, b, PP[i % 4], 67)
            if i == 4: CRASH(b)
            FXB.add(b, 0, "vinyl", 4)
        if i == 3: D.set(b, NO, "............o.oX", NO)
    elif n in ("A1", "A2"):                                           # ラップ（lo-fi）: エレピの刻み・すき間をはじく和音・低くのびるベース・レコードのノイズ
        D.set(b, KL_[i % 4], SL_[i % 4], HL_[i % 4]); bl(b, BR[i % 4]); keysp(b, KP[i % 4]); sub(b, "x-------x-------" if i % 2 else "x---------------")
        chord(PLK, b, PP[i % 4], 67)
        if i % 2 == 1 and n == "A2": arp(b, i)
        if i == 7: hook(b, 3, 4, 54)                                    # A の終わり: フックの最後の小節だけ、小さく
        FXB.add(b, 0, "vinyl", 4)
        if n == "A2" and i == 0: drone(b, 8, 50, FX2)
        if n == "A1" and i == 4: FX2.ev.append((b * 4 + 3.5, 0.5, f"{PEN}:0.5%84"))
        if last: put_bar(D, b, dict(k="X.......X.......", s="....X.....X.XXXX", h="x.x.x.x.........", t=NO, c=NO))
    elif n in ("B1", "B2"):                                           # B: 辞書のギターの和音とピアノで歌を前に。最後の小節で曲がって入る和音がふくらむ
        clean(b, ("D-----u-d---d-u-", "D---d-u---u-d---")[i % 2]); piano(b); bl(b, "X-------x---x---" if i % 2 == 0 else "X-----x-x---o---"); chord(PADS, b, "o---------------", 62)
        D.set(b, "X.......X.......", "....X.......X...", "..x...x...x...x.")
        if i % 2 == 1: chord(PLK, b, "......o.....o...", 66)
        if last:
            put_bar(D, b, dict(k="X.......X.......", s="....X...X.X.XXXX", h="x.x.x.x.........", t="..........12.3.4" if n == "B1" else NO, c=NO)); FXB.add(b, 2, "riser", 2)
            chord(BEND, b, "........X-------", 64)
    elif n in ("サビ1", "サビ2", "ラスサビ"):                          # サビ: 辞書の8ビート・左右のギター・ピアノ ＋ きらきらした和音の刻み・曲がって入る和音・歌への答え
        D.set(b, KC[i % 4], SC_[i % 4], HC[i % 4])
        if i % 4 == 0: CRASH(b)
        clean(b, ("D-D-D-DuD-D-D-Du", "D-D-D-D-D-D-DuD-")[i % 2], fe=16); arp(b, i); bl(b, BC[i % 4]); sub(b, "X---------------")
        piano(b, ((0, 8), (8, 8)), 50); chord(VOX, b, "o---------------", 64)
        chord(CHD, b, PCH[i % 4], 69)
        if i % 2 == 0: chord(BEND, b, "X-------o-------" if i % 4 == 0 else "X---------------", 64)
        if i % 4 in (1, 3) and not (n == "ラスサビ" and i >= 12): VOXL.bar(b, mv(VXA[i % 4], 4, 70))
        if i == 0 and n == "サビ1": FX2.ev.append((b * 4, 1, f"{CURTAIN}:1%80"))
        if n == "ラスサビ" and i >= 12: chord(PADS, b, "x---------------", 64); hook(b, i, 4, 80)        # 最後に、子守歌のフックが上で鳴る
        if i == 11 and n != "ラスサビ": put_bar(D, b, dict(k="X...X...X.......", s="....X...X.X.....", h="x.x.x.x.........", t="..........12.3.4", c=NO))
    elif n == "間奏":                                                  # 鼻歌のシンセがフックを歌い直す → 後半はオルゴールが上で重なる。羽音が近づいて離れる
        D.set(b, KL_[i % 4], SL_[i % 4], HL_[(i + 1) % 4]); bl(b, BR[(i + 2) % 4]); sub(b, "X---------x-----"); keysp(b, KP[(i + 1) % 4])
        HUM.bar(b, mv(HKV[i % 4], 4, 74 if i < 4 else 82)); chord(CHD, b, PCH[i % 4].replace("X", "x").replace("x", "o", 1), 69)
        if i >= 4: hook(b, i, 4, 62)
        if i == 0: CRASH(b); FXB.add(b, 0, "impact", 2); drone(b, 8, 52, FX2)
        if i == 4: FXB.add(b, 0, "kira", 2); chord(BEND, b, "X---------------", 64)
        FXB.add(b, 0, "vinyl", 4)
        if last: put_bar(D, b, dict(k="X...X...X.......", s="....X...X.X.XXXX", h="x.x.x.x.........", t=NO, c=NO))
    elif n == "落ち":                                                  # 夜の教室: エレピと歌だけ → 後半、オルゴールが小さく子守歌を思い出す
        keysp(b, ("o-------o-------", "o-----o---------")[i % 2], 62)
        if i >= 4: chord(PADS, b, "o---------------", 60); sub(b, "x---------------"); hook(b, i, 4, 48)
        if i == 0: FX2.ev.append((b * 4 + 0.5, 0.5, f"{PEN}:0.5%60"))
        if i == 7: D.set(b, NO, "........o.o.x.xX", NO); FXB.add(b, 2, "riser", 2)
    elif n == "登る":                                                  # ラップで一気に登る: ベースが1段ずつ上がる・和音の刻みが強くなっていく
        D.set(b, KL_[i % 4] if i < 4 else KC[i % 4], SL_[i % 4] if i < 6 else ("....X...X...X.X.", "x.x.x.x.X.X.XXXX")[i - 6], HL_[i % 4] if i < 4 else "x.x.x.x.x.x.x.x.")
        bl(b, BR[i % 4] if i < 4 else BC[i % 4]); keysp(b, KP[i % 4]); arp(b, i); chord(PLK, b, PP[i % 4], 67)
        if i >= 4: clean(b, "D-D-D-D-D-D-D-D-", fe=16); chord(VOX, b, "x---------------", 64); chord(CHD, b, ("o--o--o-o--o--o-", "o--o--x-o--x--x-", "x--x--x-x--x--x-", "X--X--X-X--X--X-")[i - 4], 69)
        if i == 7: FXB.add(b, 0, "riser", 4)
    elif n == "終わり":                                                 # 「おやすみなさい」とエレピ → オルゴールが小さく1小節 → ドローンが机に下りる → 「カチ」
        if i == 0: keys(b, ((0, 16),), 50); chord(PADS, b, "o---------------", 60)
        if i == 1: FX.bar(b, f"{DRONE}:4%46"); FX2.bar(b, f"R:1 {LAND}:3%70"); hook(b, 0, 4, 44)
        if i == 3: FX.bar(b, f"R:1 {CLICK}:0.5%90 R:2.5")
FXB.write()
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.fade_out = 0
S.desc = ("仮: NIKKE のマルチャーナの曲（名前・ゲームの言葉は歌詞に入れない）。眠れない辞書の形とバンド × 自作の Kawaii future bass × lo-fi ヒップホップ（ラップ）。84・嬰ト短調（サビはロ長調の和音）。"
          "ドローンの羽音と赤ペンの音で始まり、ドローンが机に下りて、あかりを消す音で終わる。効果音（羽音・赤ペン・カーテン・あかり）は自作")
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
    voice_by_scene(path, S, {}, default="clear")
    if "ラスサビ" in SC: harmony(path, S, [("ラスサビ", 12, 16, KA)], steps=2, vol=0.2)          # ラスサビの最後の2行（卒業の日に…）だけ、3度下の声
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    # 声の3つ重ね（パンくずの星座と同じやり方）: クリアの本線に、同じ旋律のウィスパー（少し左）とキュート（少し右）を小さく重ねる
    main = js["vocals"][0]; new = []
    for v_, vol_, pan_, rate_, hp_ in (("whisper", 0.36, -0.2, 5.4, 0.85), ("cute", 0.28, 0.2, 5.9, 0.95)):
        lay = _copy.deepcopy(main); lay.update(_copy.deepcopy(TETO_VOICES[v_])); lay.update({"volume": vol_, "vibratoRate": rate_, "humanPitch": hp_, "breaths": 0.0, "reverb": 0.3, "pan": pan_}); new.append(lay)
    js["vocals"] = [main] + new + js["vocals"][1:]; main["reverb"] = 0.3
    print("  声の重ね: クリア（本線）＋ウィスパー 0.36（左寄り）＋キュート 0.28（右寄り）")
    save(path, js)
js = load(path); drum_center(js)
js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.3; js["grooveFeel"] = "laidback"; js["human"] = 0.45; js["lockToKick"] = True   # lo-fi の、あと乗り・16分を跳ねる
for p_ in js["parts"]:
    p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
    if p_.get("patch") in ("kfbKawaiiSub",): p_["lockToKick"] = True
    if p_.get("noRestrike") and abs(p_.get("volume", 0.15) - 0.15) > 1e-6:
        p_["gainDb"] = round(p_.get("gainDb", 0) + 20 * __import__("math").log10(p_["volume"] / 0.15), 2); p_["volume"] = 0.15
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and (not VOCAL or p_.get("patch") != "kfbSineLead")]
save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
