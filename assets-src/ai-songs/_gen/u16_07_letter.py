# U16-07「普段着の手紙」（仮）— 2026-12-12 人間「眠れない辞書みたいな曲を作りましょう。コンセプトは飾らない言葉」（BGM と歌入りの両方）
# 眠れない辞書のシンプルさ（主役のシンセ・左右のクリーンギター・指弾きのベース・Naked Drums・目立たないピアノ）を見本に、120 で書いた新しい曲。
# 物語: 手紙を辞書で探したきれいな言葉で飾ってしまう人。読み返すほど相手が遠い。飾りをほどいて「ありがとう」「好きだよ」をそのまま渡す。
# この曲だけの仕掛け: 曲が進むほど「飾り」が消えていく。
#   - 飾りの音（オルゴール・ベル・広がり）は 前奏 → サビ1 → サビ2前半 と減り、飾らないサビ・大サビ・後奏では鳴らない
#   - 和音も、前半は maj9・13・6 などの飾った和音、飾らないサビからは三和音だけ
#   - 主役のフックは、前奏では回す音・前打ちの飾りつき、間奏では半分、後奏では飾りなし
#   - 「書き直し」: オルゴールが飾ったフックを1小節弾き、次の小節でギターと主役が同じ形を素のまま弾き直す
# 形: 飾った前奏 → 言い直し（全員止まり、素の C を1回）→ A1 → B1 → サビ1 → 間奏 → A2 → B2 → サビ2 → Cメロ → 書き直し → 飾らないサビ → 大サビ（ニ長調）→ 後奏（ギターの和音1つで終わる）
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("99", "u16-07-letter", "普段着の手紙（仮）", "A Letter in Everyday Clothes", 120, 4, "C", "major", "歌もののポップロック（120・眠れない辞書の形を見本に）")
S.kit = "naked"; S.flags = "--bass finger " + S.flags + " --space room --space-wet 0.12"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.38

HKC = ["Cmaj9", "Em7", "Fmaj9", "G6", "Am9", "Em7", "Fmaj9", "Abmaj7"]
AC = ["Cmaj9", "G/B", "Am7", "Am7/G", "Fmaj7", "C/E", "Dm7", "G7sus4", "Cmaj9", "G/B", "Am7", "Bb6", "Fmaj7", "Fm6", "C/G", "G7"]
BCH = ["Dm7", "Em7", "Fmaj7", "G6", "Dm7", "Em7", "Abmaj7", "G7sus4"]
CHO = ["Fmaj9", "G6", "Em7", "Am9", "Dm9", "G13", "Cmaj9", "C7", "Fmaj9", "G6", "Em7", "A7", "Dm9", "Fm6", "Cmaj9/G", "G7sus4"]
PLAIN = ["F", "G", "Em", "Am", "Dm", "G", "C", "C7", "F", "G", "Em", "A", "Dm", "Fm", "C", "G"]          # 飾らないサビ: 三和音だけ
CH = {"飾った前奏": HKC[:4], "前奏（バンド）": HKC[4:], "言い直し": ["C"], "A1": AC, "B1": BCH, "サビ1": CHO, "間奏": HKC[:7] + ["G7sus4"], "A2": AC[:8], "B2": BCH, "サビ2": CHO,
      "Cメロ": ["Am9", "Em7/G", "Fmaj7", "Cmaj7/E", "Dm9", "Am7/C", "Bbmaj7", "E7sus4"],
      "書き直し": ["Cmaj9", "C", "Fmaj9", "F", "Am9", "Am", "F", "G"],
      "飾らないサビ": PLAIN, "大サビ": ["G", "A", "F#m", "Bm", "Em", "Gm", "D", "D"], "後奏": ["D", "F#m", "G", "A", "D", "D"]}
KIND = {"飾った前奏": "intro", "前奏（バンド）": "intro", "言い直し": "break", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "A2": "verse", "B2": "pre", "サビ2": "chorus",
        "Cメロ": "bridge", "書き直し": "build", "飾らないサビ": "chorus", "大サビ": "chorus", "後奏": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL_C = {0, 2, 4, 5, 7, 9, 11}; SCL_D = {2, 4, 6, 7, 9, 11, 1}
def scl(b): return SCL_D if S.scene_of(b)[0] in ("大サビ", "後奏") else SCL_C

# ================= 音名の道具 =================
NM = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def mid(n):
    m = _re.match(r"([A-G])([#b]?)(\d)", n); return 12 * (int(m[3]) + 1) + NM[m[1]] + (1 if m[2] == "#" else -1 if m[2] == "b" else 0)
def toks(l): return [[x.split(":")[0], float(x.split(":")[1])] for x in l.split()]
def untok(t): return " ".join(f"{n}:{round(d, 4):g}" for n, d in t)
def up1(m, sc=SCL_C):
    for k in (1, 2):
        if (m + k) % 12 in sc: return m + k
    return m + 2
def dn1(m, sc=SCL_C):
    for k in (1, 2):
        if (m - k) % 12 in sc: return m - k
    return m - 2
def orn(l, lvl):
    """フックに飾りをつける。lvl 2: 前打ち・回す音・休みに16分の拾い　lvl 1: 長い音の前打ちだけ　lvl 0: そのまま"""
    if lvl == 0: return l
    t = toks(l); out = []
    for j, (n, L) in enumerate(t):
        if n == "R":
            nxt = t[j + 1][0] if j + 1 < len(t) else "R"
            if lvl == 2 and L >= 0.5 and nxt != "R":
                m = mid(nxt); out += [["R", L - 0.5], [N(dn1(dn1(m))), 0.25], [N(dn1(m)), 0.25]]
            else: out.append([n, L])
            continue
        m = mid(n)
        if lvl == 2 and L >= 1.5: out += [[N(up1(m)), 0.25], [n, 0.25], [N(dn1(m)), 0.25], [n, L - 0.75]]
        elif L >= 1: out += [[N(up1(m)), 0.25], [n, L - 0.25]]
        else: out.append([n, L])
    out = [x for x in out if x[1] > 1e-6]
    return untok(out)
def tp(l, k): return untok([[n if n == "R" else N(mid(n) + k), L] for n, L in toks(l)])

# ================= 旋律（歌の高さで書く）=================
HOOK = ["R:0.5 G4:0.5 C5:1.5 D5:0.5 E5:1", "D5:0.5 B4:1 G4:0.5 B4:2", "R:0.5 A4:0.5 C5:0.5 E5:0.5 G5:1.5 F5:0.5", "E5:1 D5:1 R:2",
        "R:0.5 C5:0.5 E5:1.5 G5:0.5 B5:1", "A5:1 G5:0.5 E5:0.5 D5:2", "R:0.5 C5:0.5 F5:0.5 E5:0.5 C5:1 A4:1", "G4:1.5 Eb5:0.5 C5:2"]
M_A1 = ["R:1 E4:0.5 E4:0.5 G4:0.5 E4:0.5 D4:1", "D4:0.5 B3:0.5 D4:1 R:2",
        "R:0.5 C4:0.5 C4:0.5 E4:0.5 A4:0.5 G4:0.5 E4:0.5 G4:0.5", "A4:1.5 G4:0.5 E4:1 R:1",
        "R:0.5 A4:0.5 A4:0.5 C5:0.5 A4:0.5 G4:0.5 F4:1", "E4:0.5 G4:0.5 G4:0.5 E4:0.5 C4:1 R:1",
        "D4:0.5 F4:0.5 A4:0.5 C5:0.5 B4:0.5 A4:0.5 F4:0.5 A4:0.5", "G4:1 D4:2 R:1",
        "R:0.5 G4:0.5 G4:0.5 B4:0.5 G4:0.5 E4:0.5 D4:1", "D4:0.5 E4:0.5 G4:0.5 A4:0.5 G4:1 R:1",
        "R:0.5 C5:0.5 B4:0.5 A4:0.5 E4:0.5 G4:0.5 A4:1", "F4:1.5 D4:0.5 F4:1 R:1",
        "R:0.5 A4:0.5 C5:0.5 A4:0.5 G4:0.5 F4:0.5 A4:1", "Ab4:1 G4:0.5 F4:0.5 Ab4:1 R:1",
        "R:0.5 E4:0.5 G4:0.5 C5:0.5 B4:0.5 G4:0.5 A4:1", "B4:1.5 D5:0.5 B4:1 R:1"]
M_A2 = ["R:1 G4:0.5 G4:0.5 E4:0.5 G4:0.5 C5:1", "B4:0.5 G4:0.5 D4:1 R:2",
        "C4:0.5 E4:0.5 E4:0.5 G4:0.5 A4:0.5 B4:0.5 C5:0.5 A4:0.5", "G4:1 E4:0.5 G4:0.5 A4:1 R:1",
        "R:0.5 C5:0.5 C5:0.5 A4:0.5 C5:0.5 D5:0.5 C5:1", "G4:0.5 E4:0.5 G4:0.5 A4:0.5 G4:1 R:1",
        "R:0.5 F4:0.5 A4:0.5 C5:0.5 D5:0.5 C5:0.5 A4:0.5 C5:0.5", "D5:2 C5:1 R:1"]
M_B1 = ["R:0.5 D4:0.5 F4:0.5 A4:0.5 C5:1 A4:1", "B4:0.5 A4:0.5 G4:0.5 E4:0.5 G4:1 R:1",
        "R:0.5 F4:0.5 A4:0.5 C5:0.5 E5:0.5 D5:0.5 C5:0.5 A4:0.5", "B4:0.5 D5:0.5 E5:0.5 D5:0.5 B4:0.5 G4:0.5 R:1",
        "R:0.5 D5:0.5 C5:0.5 A4:0.5 F4:0.5 A4:0.5 C5:1", "B4:0.5 G4:0.5 E4:0.5 G4:0.5 B4:1 R:1",
        "R:0.5 C5:0.5 Eb5:0.5 C5:0.5 G4:0.5 Ab4:0.5 C5:0.5 Eb5:0.5", "D5:1.5 C5:0.5 R:2"]
M_B2 = ["R:0.5 D4:0.5 F4:0.5 A4:0.5 C5:0.5 A4:0.5 C5:1", "B4:0.5 A4:0.5 G4:0.5 B4:0.5 E5:1 R:1",
        "R:0.5 F4:0.5 A4:0.5 C5:0.5 E5:0.5 D5:0.5 C5:1", "B4:0.5 D5:0.5 E5:0.5 G4:0.5 B4:1 R:1",
        "R:0.5 D5:0.5 D5:0.5 C5:0.5 A4:0.5 F4:0.5 A4:1", "B4:0.5 G4:0.5 E4:0.5 G4:0.5 B4:0.5 D5:0.5 R:1",
        M_B1[6], "D5:1.5 C5:0.5 R:2"]
M_C1 = ["E5:1.5 D5:0.5 C5:0.5 A4:0.5 C5:1", "B4:0.5 C5:0.5 D5:1 G4:1 R:1",
        "R:0.5 G4:0.5 B4:0.5 D5:0.5 E5:1 D5:0.5 B4:0.5", "C5:1 B4:0.5 A4:0.5 A4:1 R:1",
        "A4:0.5 A4:0.5 C5:0.5 E5:0.5 F5:1 E5:0.5 D5:0.5", "D5:0.5 E5:0.5 D5:1 B4:1 R:1",
        "R:0.5 E5:0.5 D5:0.5 C5:0.5 B4:0.5 C5:0.5 G4:1", "C5:2 Bb4:1 R:1",
        "E5:1 E5:0.5 D5:0.5 C5:0.5 A4:0.5 C5:1", "B4:0.5 C5:0.5 E5:2 R:1",
        "B4:0.5 B4:0.5 D5:0.5 E5:0.5 D5:0.5 B4:0.5 G4:1", "C#5:2 A4:1 R:1",
        "R:0.5 F4:0.5 A4:0.5 D5:0.5 E5:1.5 D5:0.5", "C5:1 Ab4:0.5 C5:0.5 D5:1 R:1",
        "R:0.5 E5:0.5 E5:0.5 D5:0.5 C5:0.5 D5:0.5 E5:1", "D5:1 C5:0.5 B4:0.5 C5:1 R:1"]
M_C2 = list(M_C1); M_C2[4] = "R:0.5 A4:0.5 C5:0.5 E5:0.5 F5:1 E5:0.5 D5:0.5"; M_C2[7] = "C5:1 C5:1 Bb4:1 R:1"; M_C2[5] = "D5:0.5 E5:0.5 D5:0.5 C5:0.5 B4:1 R:1"; M_C2[13] = "C5:1 Ab4:0.5 C5:0.5 D5:0.5 C5:0.5 R:1"
M_C3 = list(M_C1); M_C3[1] = "B4:0.5 C5:0.5 D5:2 R:1"; M_C3[2] = "G4:0.5 G4:0.5 B4:0.5 D5:0.5 E5:1 D5:0.5 B4:0.5"; M_C3[3] = "C5:1.5 B4:0.5 A4:1 R:1"
M_C3[4] = M_C2[4]; M_C3[5] = "D5:1 E5:1 D5:1 R:1"; M_C3[6] = "R:0.5 E5:0.5 D5:0.5 C5:0.5 B4:1 G4:1"; M_C3[8] = "E5:1.5 D5:0.5 C5:0.5 A4:0.5 C5:1"; M_C3[9] = "B4:1 E5:2 R:1"
M_BIG = ["F#5:1.5 E5:0.5 D5:0.5 B4:0.5 D5:1", "C#5:0.5 D5:0.5 E5:2 R:1", "R:0.5 A4:0.5 C#5:0.5 E5:0.5 F#5:1.5 E5:0.5", "D5:1 C#5:0.5 B4:0.5 B4:1 R:1",
         "B4:0.5 B4:0.5 D5:0.5 E5:0.5 F#5:1 E5:0.5 D5:0.5", "E5:0.5 F#5:0.5 E5:1 Bb4:1 R:1", "R:0.5 F#5:0.5 E5:0.5 D5:0.5 C#5:0.5 D5:0.5 E5:0.5 F#5:0.5", "E5:1 D5:0.5 D5:0.5 D5:2"]
M_CM = ["R:1 A4:0.5 B4:0.5 C5:1 B4:0.5 A4:0.5", "G4:1 E4:0.5 G4:0.5 A4:0.5 B4:0.5 R:1", "A4:0.5 A4:0.5 A4:0.5 C5:0.5 F5:1 E5:0.5 C5:0.5", "E5:1 D5:0.5 C5:0.5 B4:1 G4:0.5 R:0.5",
        "R:0.5 F4:0.5 A4:0.5 D5:0.5 C5:1 A4:0.5 C5:0.5", "C5:1 B4:0.5 A4:0.5 G4:0.5 E4:0.5 R:1", "R:0.5 D5:0.5 D5:0.5 F5:0.5 E5:0.5 D5:0.5 A4:0.5 Bb4:0.5", "B4:1.5 A4:0.5 B4:1 R:1"]
def vary(l, k):                                             # 小節ごとにリズムの形を変える（つっこむ 3/4+1/4・のばしを長く・前に食う）
    t = [[x.split(":")[0], float(x.split(":")[1])] for x in l.split()]
    nt = [j for j, x in enumerate(t) if x[0] != "R"]
    if k % 3 == 0:
        for j in range(len(t) - 1):
            if t[j][0] != "R" and t[j + 1][0] != "R" and t[j][1] == 0.5 and t[j + 1][1] == 0.5: t[j][1], t[j + 1][1] = 0.75, 0.25; break
    elif k % 3 == 1:
        if len(t) >= 2 and t[-1][0] != "R" and t[-2][0] != "R" and t[-1][1] == 1 and t[-2][1] == 1: t[-2][1], t[-1][1] = 1.5, 0.5
        elif t[0][0] == "R" and t[0][1] == 0.5 and t[1][1] == 0.5: t[0][1], t[1][1] = 0.25, 0.75
    else:
        if len(t) >= 2 and t[-1][0] == "R" and t[-1][1] == 1 and t[-2][1] == 1: t[-2][1], t[-1][1] = 1.5, 0.5
        elif t[0][0] == "R" and t[0][1] == 1 and t[1][1] == 0.5: t[0][1], t[1][1] = 0.5, 1.0
    return " ".join(f"{n}:{d:g}" for n, d in t)
VO = int(_os.environ.get("VARY", "0"))                        # 楓のしおりと歌のリズムが 74% 似た → 小節ごとにリズムの形を変える
def VV(ls, o): return [vary(l, i + o + VO) for i, l in enumerate(ls)]
M_A1 = VV(M_A1, 1); M_A2 = VV(M_A2, 2); M_B1 = VV(M_B1, 0); M_B2 = VV(M_B2, 1); M_C1 = VV(M_C1, 2); M_C2 = VV(M_C2, 2); M_C3 = VV(M_C3, 2); M_CM = VV(M_CM, 2); M_BIG = VV(M_BIG, 0)
WR = [orn(HOOK[0], 2), HOOK[0], orn(HOOK[2], 2), HOOK[2], orn(HOOK[4], 2), HOOK[4], HOOK[6], "R:4"]   # 書き直し: 飾った形 → 素の形
MEL = {"飾った前奏": [orn(x, 2) for x in HOOK[:4]], "前奏（バンド）": [orn(x, 2) for x in HOOK[4:]], "言い直し": ["R:4"], "A1": M_A1, "B1": M_B1, "サビ1": M_C1, "間奏": [orn(x, 1) for x in HOOK[:7]] + ["G4:1 B4:1 D5:1 R:1"],
       "A2": M_A2, "B2": M_B2, "サビ2": M_C2, "Cメロ": M_CM, "書き直し": WR, "飾らないサビ": M_C3, "大サビ": M_BIG,
       "後奏": [tp(x, 2) for x in HOOK[:4]] + ["R:0.5 A4:0.5 D5:1 E5:1 F#5:1", "D5:4"]}
for _k, _v in MEL.items():
    assert len(_v) == len(CH[_k]), (_k, len(_v))
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1]) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)

# 歌詞（1小節の音の数＝かなの数。「っ」「ー」なし・曲名の言葉なし）
LYR = {"A1": ["びんせんに", "かいた", "じしょでみつけた", "ことば", "ほしのなまえ", "はなのいろ", "きれいにならべて", "ふと",
              "りぼんかけた", "そのあとで", "よみかえすと", "なぜか", "きみのかおが", "みえない", "かざるほどに", "とおく"],
       "B1": ["ほんとうは", "ひとことで", "いいはずなのに", "のどのおくで", "ことばがまた", "よそゆきに", "きがえてしまう", "ねえ"],
       "サビ1": ["ほどいてよ", "りぼんを", "なにもつけず", "いいから", "ふるえるこえの", "まんまで", "きみのなまえ", "よぶ",
               "じょうずじゃない", "けれど", "まがるせんでも", "いい", "そのままの", "わたしで", "そばにいても", "いいかな"],
       "A2": ["けしごむで", "けした", "むずかしいかんじ", "いくつも", "のこるものは", "ひらがなの", "みじかいことば", "だけ"],
       "B2": ["わらわれても", "かまわない", "へたなままで", "いいんだと", "きみがまえに", "いつかくれた", "あのひのこえが", "ほら"],
       "サビ2": ["ほどいてよ", "りぼんを", "なにもつけず", "いいから", "かざりのない", "びんせんを", "きみのてへと", "わたす",
               "よみにくいと", "わらう", "きみのよこがお", "すき", "そのままの", "こえだけで", "そばにいても", "いいかな"],
       "Cメロ": ["ほんとうは", "こわいんだ", "はだかのこころ", "みせるのが", "だけどきみは", "わらわない", "ただうなずいて", "くれた"],
       "飾らないサビ": ["ありがとう", "きみに", "いちばんさきに", "いうよ", "じょうずじゃない", "けれど", "まよわない", "もう",
                  "すきだよと", "ただ", "それだけでいい", "いま", "そのままの", "わたしで", "そばにいても", "いいかな"],
       "大サビ": ["ありがとう", "そして", "これからも", "よろしく", "いつもどおりの", "ふたりで", "あるいてゆこう", "このまま"]}
BAD = [(_k, _j, _w, len(morae(_w)), sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))) for _k, _v in LYR.items() for _j, _w in enumerate(_v)
       if len(morae(_w)) != sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))]
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
assert not any(("ふだんぎ" in w or "てがみ" in w) for v in LYR.values() for w in v)
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)

def phrase(s, mode):
    out = []; pos = 0.0; first = True
    for x in s.split():
        m = _re.match(r"^([A-G][#b]?\d|R):([0-9.]+)([!,_]?)$", x)
        if not m: out.append(x); continue
        n, L, mk = m[1], float(m[2]), m[3]
        if n == "R": out.append(x); pos += L; continue
        on = abs(pos - round(pos)) < 1e-6
        if mode == "verse" and not on and L == 0.5: out += [f"{n}:0.375,", "R:0.125"]; pos += L; first = False; continue
        if mode == "chorus" and (first or L >= 1.5): mk = "!"
        elif mode in ("verse", "soft") and not on: mk = mk or ","
        elif mode == "orn" and L <= 0.25: mk = mk or ","
        out.append(f"{n}:{L:g}{mk}"); pos += L; first = False
    return " ".join(out)
MODE = {"verse": "verse", "pre": "pre", "chorus": "chorus", "intro": "orn", "solo": "orn", "bridge": "soft", "outro": "soft", "build": "chorus", "break": "soft"}

# ================= 楽器 =================
LEAD = S.track("主役（丸いリード）", "lead", patch="picoLeadRound", volume=0.15, pan=0.0, reverb=0.3,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 4200, "q": 0.5}, {"type": "eq", "low": -2, "mid": -1.0, "midHz": 2000, "high": -3},
                   {"type": "plate", "mix": 0.3, "size": 1.5, "tone": -0.15}, {"type": "widen", "mix": 0.3}])
MBM = S.track("飾り（オルゴールの旋律）", "lead", patch="kfbMusicBox", volume=0.07, pan=0.0, reverb=0.35,
              fx=[{"type": "plate", "mix": 0.38, "size": 1.9, "tone": -0.2}, {"type": "widen", "mix": 0.45}])
MB = S.track("飾り（オルゴールの分散和音）", "keys", patch="kfbMusicBox", volume=0.045, pan=0.2, reverb=0.35,
             fx=[{"type": "plate", "mix": 0.4, "size": 2.0, "tone": -0.2}, {"type": "widen", "mix": 0.5}])
BELL = S.track("飾り（ベル）", "keys", patch="kfbOdinEtherealBells", volume=0.035, pan=-0.2, reverb=0.35,
               fx=[{"type": "plate", "mix": 0.35, "size": 1.8, "tone": -0.2}, {"type": "widen", "mix": 0.4}])
PAD = [S.track(f"飾り（広がり）{i + 1}", "pad", patch="kfbShimmerPad", volume=0.012, pan=(-0.3, 0.3, 0.0)[i], reverb=0.4,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 5000, "q": 0.6}]) for i in range(3)]
PL = S.track("ピアノ（左手）", "piano", volume=0.045, pan=-0.05, reverb=0.24)
PIANO = [S.track(f"ピアノ（右手）{i + 1}", "piano", volume=0.038, pan=0.08, reverb=0.26) for i in range(3)]
BASS = S.track("指弾きのベース", "bass", **{**rock_bass_spec(0.2), "ampDrive": 0.08})
CSP = lambda v, pn, sus: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "reverb": 0.2, "humanPitch": 0, "sustain": sus, "release": 0.4,
                          "fx": [{"type": "filter", "kind": "highpass", "freq": 130, "q": 0.7}]}
GL = [S.track(f"Lギター（クリーンのかき鳴らし）{i + 1}弦め", "guitar", **CSP(0.062, -0.6, 1.2)) for i in range(6)]
GR = [S.track(f"Rギター（クリーン）{i + 1}弦め", "guitar", **CSP(0.058, 0.6, 2.4)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 1771), G2.Strummer(GR, S, 1772)
for _st in (SL, SR):                                           # 8分をぜんぶダウンで弾く型は feel="down"
    _st._bar0 = _st.bar
    def _bar(b, pat, shape, *a, _o=_st, **k):
        p_ = pat.replace(" ", "")
        if "feel" not in k and not any(c in "uU" for c in p_) and any(p_[j] in "Dd" for j in (2, 6, 10, 14)): k["feel"] = "down"
        return _o._bar0(b, pat, shape, *a, **k)
    _st.bar = _bar
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.028, pan=0, reverb=0.3)

def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def sh_open(b):
    c = simple(S.chords[b]); return G2.open_shape(c) or G2.low_shape(c, with_third=True)
def lo_of(b): return G2.low_shape(simple(S.chords[b]), with_third=True)
TRI = [None]
def strum(b, pl, pr):
    c = simple(S.chords[b]); TRI[0] = G2.triad(c, TRI[0], top_lo=66, top_hi=74, groups=((2, 3, 4), (3, 4, 5)))
    SL.bar(b, pl, sh_open(b)); SR.bar(b, pr, TRI[0])
def bnote(b, lo=28):
    ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else root(ch); return lo + ((PCX[bn] - lo) % 12)
def bline(b, pat, steps, lo=28):
    ch = S.chords[b]; r = bnote(b, lo); sc = scl(b)
    cp = {x % 12 for x in voice(ch, 60, 4)}
    ok = {pc for pc in sc if pc in cp or not any((pc - c) % 12 in (1, 11) for c in cp)} | cp | {r % 12}
    L = [m for m in range(r - 12, r + 25) if m % 12 in ok]; z = L.index(r)
    st = steps.split(); n = pat.count("x") + pat.count("X")
    seq = [L[z - 1] if x == "a" else L[z + int(x)] for x in (st * 16)[:n]]
    it = iter(seq); BASS.bar(b, grid(pat, lambda i: next(it)))
def pl2(b, kind):                                              # ピアノの左手: 根音を低く（和音を両手で弾くイメージ）
    r = bnote(b, 36); f = r + 7
    BASS_PAT = {"long": f"{N(r)}:4", "half": f"{N(r)}:2 {N(f)}:2", "walk": f"{N(r)}:1.5 {N(f)}:0.5, {N(r + 12)}:2"}
    PL.bar(b, BASS_PAT[kind])
def mbox(b, k):                                                # オルゴールの分散和音（16分。上下になぞるだけにしない並び）
    pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; ts = [m for m in range(76, 98) if m % 12 in pcs]
    seq = ("0241.3524.1320..", "02.31.4.2531.42.", "1.3.0241.3.5243.")[k % 3]
    out = []; i = 0
    while i < 16:
        if seq[i] == ".":
            L = 1
            while i + L < 16 and seq[i + L] == ".": L += 1
            out.append(f"R:{L * 0.25:g}"); i += L
        else: out.append(f"{N(ts[int(seq[i]) % len(ts)])}:0.25,"); i += 1
    MB.bar(b, " ".join(out))
def bell(b, k):
    pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; ts = [m for m in range(84, 100) if m % 12 in pcs]
    a_, b_ = ts[k % len(ts)], ts[(k + 2) % len(ts)]
    BELL.bar(b, ("R:0.5 A:1.5, R:1 B:1,", "A:1, R:1.5 B:1.5,")[k % 2].replace("A:", N(a_) + ":").replace("B:", N(b_) + ":"))

ARP_R = ("0---3-1---4-2-3-", "0-2---4-3---1-2-")               # 右のエレキ: 間をあけた分散和音
ST_A0 = ("D-------D-------", "D-------D---D---")              # A1 前半: 2分の「ジャーン」（見本1の8分のかき鳴らしを、静かな所ではゆっくり）
ST_A = ("D-D-D-D-D-D-D-D-", "D-D-D-D-D-D-D-D-")               # A1 後半・A2: 8分のかき鳴らし
ST_B = ("D-u-D-u-D-u-D-u-", "D---D-u-D-u-D-u-")
ST_C = ("D---D-u---u-D-u-", "D-u-D-u---u-D-u-", "D---D-u-D-u-D-u-", "D-u---u-D-u-D-U-")
ST_P = ("D-D-D-D-D-D-D-D-", "D-D-D---D-D-D-D-")               # 飾らないサビ: まっすぐ8分で強く
BA0 = (("x-------x-----x-", "0 0 4"), ("x-----x-------x-", "0 7 4"))
BA = (("x--x--x---x-x---", "0 0 4 7 4"), ("x--x--x---x---x-", "0 0 4 2 a"))
BB = (("x-x-x-x-x-x-x-x-", "0 0 0 0 4 4 2 2"), ("x-x-x-x-x-x-x-x-", "0 0 0 0 7 7 4 a"))
BC = (("x---x-x---x-x---", "0 0 7 0 4"), ("x---x-x---x-x-x-", "0 0 7 0 4 2"), ("x-x---x-x---x---", "0 0 7 0 4"), ("x---x-x-x---x-x-", "0 0 4 7 0 2"))
BP = (("X-x-x-x-X-x-x-x-", "0 0 0 0 0 0 7 4"), ("X-x-x-x-X-x-xxx-", "0 0 0 0 0 0 4 2 a"))
LIB = Library(seed=1771); TR = _rnd.Random(1771)
GR_ = {"a0": [dict(k="X.......x.x.....", s="............o...", h="x...x...x...x..."), dict(k="X.......x.......", s="....o.......o..o", h="x...x...x...x...")],   # A1 前半: 4分のハイハット
       "a": [dict(k="X.......x.x.....", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X..x....x.......", s="....X.......X..o", h="x.x.x.x.x.x.x.xO")],
       "a2": [dict(k="X......xx.......", s="....X.......X...", h="x.x.xxx.x.x.xxx."), dict(k="X......xx..x....", s="....X..o....X...", h="x.x.xxx.x.x.xxO.")],   # A2: 16分を少しまぜて動く
       "pre": [dict(k="X...X...X...X...", s="....X.......X...", h="..x...x...x...x."), dict(k="X...X...X...X.x.", s="....X.......X.oo", h="..x...x...x...x.")],  # B: 4つ打ちに裏のハイハット
       "cho": [dict(k="X.....x...X.....", s="....X.......X...", h="x.x.x.x.x.x.x.O."), dict(k="X.....x...X...x.", s="....X..o....X...", h="x.x.x.x.x.x.x.x.")],
       "ride": [dict(k="X.....x...X.....", s="....X.......X...", h=NO, c="r.r.r.r.r.r.r.r."), dict(k="X.....x...X..x..", s="....X.......X..o", h=NO, c="r.r.r.r.r.r.r.r.")],
       "plain": [dict(k="X.X...x.X.X...x.", s="....X.......X...", h="O.x.O.x.O.x.O.x."), dict(k="X.X...x.X.....x.", s="....X..o....X.X.", h="O.x.O.x.O.x.O.x.")],
       "still": [dict(k="X...............", s=NO, h=NO, t=NO, c=NO), dict(k="X.......x.......", s=NO, h=NO, t=NO, c=NO)]}
LIN4 = ["SK1K", "1K4K", "S1S4", "K2K4"]; LIN8 = ["SK1K2K44", "S1S2K4K4", "SSK1K2K4", "1K2KSN44"]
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
def drum(b, kind, fill=None, crash_=False, i=0):
    g = GR_[kind][i % 2]; bar = {"k": g["k"], "s": g["s"], "h": g["h"], "t": g.get("t", NO), "c": g.get("c", NO)}
    if fill == "lin4": put_lin(bar, TR.choice(LIN4))
    elif fill == "lin8": put_lin(bar, TR.choice(LIN8))
    elif fill == "gmd":
        f = LIB.gmd_fill_bar(bpm=120, energy=(0.45, 0.9))
        if f: bar.update({k: f[k] for k in "kshtc"})
        else: put_lin(bar, TR.choice(LIN8))
    if crash_: bar["c"] = "C" + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)
def fill_at(i, L):
    if i == L - 1: return TR.choice(("gmd", "lin8"))
    return "lin4" if i % 4 == 3 else None

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if VOCAL and n in LYR: V.bar(b, ln); LY.bar(b, ln, LYR[n][i])       # 歌う所: 主役のシンセは鳴らさない（歌をなぞるリードはなし）
    elif ln != "R:4" and not (n == "書き直し" and i in (0, 2, 4)):
        LEAD.bar(b, phrase(ln, MODE[kd]))
    if n == "前奏（バンド）": n, i, L = "飾った前奏", i + 4, 8             # 前奏の後半（大きさを別に決めるため場面を分けた）
    if n == "飾った前奏":                                    # 前半: オルゴールと広がりと飾ったフックだけ。後半: バンドが入る
        mbox(b, i); held(PAD, b, 67, "?:4")
        if i < 4:
            held(PIANO, b, 72, ("?:4,", "R:2 ?:2,")[i % 2]); bell(b, i); pl2(b, "long")              # 前奏が小さすぎないように、飾りの鍵盤をもう少し
            if i == 3: RIS.bar(b, "D4:4")
        else:
            strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); bline(b, *BC[i % 4]); drum(b, "cho", fill=fill_at(i, L), crash_=i == 4, i=i); bell(b, i)
            held(PIANO, b, 67, "R:0.5 ?:1.5, R:0.5 ?:1.5,"); pl2(b, "half")
    elif n == "言い直し":                                    # 全員止まり、Rギターの素の C を1回だけ
        SR.bar(b, "D---------------", sh_open(b))
    elif kd == "verse":
        if n == "A1" and i < 8:                              # ベース・キック・ギター1本
            SL.bar(b, ST_A0[i % 2], sh_open(b)); bline(b, *BA0[i % 2]); drum(b, "a0", fill="lin4" if i == 7 else None, i=i)
            if i >= 4: pl2(b, "long")
        else:
            SL.bar(b, ST_A[i % 2], lo_of(b)); SR.arp(b, ARP_R[i % 2], sh_open(b))
            if n == "A1": bline(b, *BA0[i % 2]); drum(b, "a", fill=fill_at(i, L) if i % 4 == 3 else None, crash_=i == 8, i=i)
            else: bline(b, *BA[i % 2]); drum(b, "a2", fill=fill_at(i, L) if i % 4 == 3 else None, crash_=i == 0, i=i)
            pl2(b, "half"); held(PIANO, b, 64, "R:1 ?:1, R:1 ?:1,")
    elif kd == "pre":
        strum(b, ST_B[i % 2], ST_B[(i + 1) % 2]); drum(b, "pre", fill=fill_at(i, L), crash_=i == 0, i=i); bline(b, *BB[i % 2])
        pl2(b, "walk"); held(PIANO, b, 65 + i // 3, "?:2, ?:2,")
        if i == L - 2: RIS.bar(b, "D4:8")
    elif n in ("サビ1", "サビ2"):
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); bline(b, *BC[i % 4])
        drum(b, "cho" if n == "サビ1" else "ride", fill=fill_at(i, L), crash_=i % 8 == 0, i=i)
        pl2(b, "half"); held(PIANO, b, 67, "R:0.5 ?:1.5, R:0.5 ?:1.5,")
        if n == "サビ1" or i < 8: bell(b, i)
        if n == "サビ1": held(PAD, b, 67, "?:4")
    elif n == "間奏":                                         # フック（飾りは半分）
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); bline(b, *BC[i % 4]); drum(b, "cho", fill=fill_at(i, L), crash_=i == 0, i=i)
        pl2(b, "half"); held(PAD, b, 67, "?:4")
        if i % 2 == 0: mbox(b, i)
    elif n == "Cメロ":                                        # ドラムを抜き、ピアノとギターの分散和音
        SR.arp(b, ARP_R[i % 2], sh_open(b)); pl2(b, "long"); held(PIANO, b, 64, "?:2, R:1 ?:1,"); drum(b, "still", i=i)
        BASS.bar(b, f"{N(bnote(b))}:4")
        if last: put_bar(D, b, dict(k="X.......X.......", s="........o.o.oOOO", h=NO, t=NO, c=NO))
    elif n == "書き直し":                                     # 飾った1小節（オルゴール）→ 素の1小節（ギターと主役）
        if i in (0, 2, 4):
            MBM.bar(b, phrase(ln, "orn")); held(PAD, b, 67, "?:4")
            if i > 0: put_bar(D, b, dict(k=NO, s=NO, h="x...x...x...x...", t=NO, c=NO))
        elif i in (1, 3, 5):
            pat = {1: "D-------D-------", 3: "D---D---D---D---", 5: "D-D-D-D-D-D-D-D-"}[i]
            SL.bar(b, pat, sh_open(b)); SR.bar(b, pat, sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:2 {N(bnote(b))}:2" if i < 5 else grid("x-x-x-x-x-x-x-x-", lambda _: bnote(b)))
            put_bar(D, b, {1: dict(k="X.......X.......", s=NO, h=NO, t=NO, c="C..............."),
                           3: dict(k="X.......X.......", s="....X.......X...", h=NO, t=NO, c="C..............."),
                           5: dict(k="X.....x.X.......", s="....X.......X...", h="x.x.x.x.x.x.x.x.", t=NO, c="C...............")}[i])
        else:
            strum(b, ST_P[0], ST_P[1]); bline(b, *BP[i % 2]); drum(b, "plain" if i == 6 else "plain", fill="gmd" if last else None, crash_=i == 6, i=i)
            if last: RIS.bar(b, "D4:4")
    elif n == "飾らないサビ" and last:                         # 大サビ（転調）の前: 3拍めで全員止まり、スネアで駆け上がる
        SL.bar(b, "D-D-D-D-D-------", sh_open(b)); SR.bar(b, "D-D-D-D-D-------", sh_open(b)); BASS.bar(b, grid("x-x-x-x-x.......", lambda _: bnote(b)))
        put_bar(D, b, dict(k="X...X...X.......", s="....X...XxXxXXXX", h="x.x.x.x.........", t=NO, c=NO)); RIS.bar(b, "D4:4"); pl2(b, "half")
    elif n in ("飾らないサビ", "大サビ"):                      # 三和音だけ。飾りの音なし。いちばん強く
        strum(b, ST_P[i % 2], ST_C[(i + 1) % 4]); bline(b, *BP[i % 2])
        drum(b, "plain", fill=fill_at(i, L), crash_=i % 4 == 0, i=i); pl2(b, "half"); held(PIANO, b, 67, "?:1, ?:1, ?:1, ?:1,")
    elif n == "後奏":                                         # フックを飾りなしで。最後はギターの和音1つ
        if i < 4:
            strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); bline(b, *BC[i % 4]); drum(b, "ride", fill="lin4" if i == 3 else None, crash_=i == 0, i=i)
            pl2(b, "half")
        elif i == 4:
            SR.bar(b, "D-------D-------", sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:4"); put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c="C..............."))
            pl2(b, "long")
        else:
            SR.bar(b, "D---------------", sh_open(b))
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.fade_out = 0
S.desc = ("仮: 眠れない辞書のシンプルさを見本に、120 で書いた歌もののポップロック。ハ長調（大サビと後奏はニ長調）。コンセプト「飾らない言葉」。"
          "曲が進むほど飾りの音（オルゴール・ベル・広がり）と飾りの多い和音が消え、飾らないサビで三和音とバンドだけがいちばん強く鳴る。"
          "書き直しの場面では、オルゴールの飾ったフックを、ギターと主役が素のまま弾き直す。最後はギターの和音1つで終わる。自作")
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, final_gain, scene_gain
path = _sys.argv[1]
js = load(path)
for _st in (SL, SR): _st.velocity(js)
save(path, js)
FG = {"飾った前奏": 7.0, "前奏（バンド）": 7.0, "言い直し": 1.6, "A1": 2.4, "B1": 1.5, "サビ1": 1.7, "間奏": 1.4, "A2": 1.3, "B2": 1.4, "サビ2": 1.8, "Cメロ": 2.0, "書き直し": 1.9, "飾らないサビ": 1.9, "大サビ": 2.0, "後奏": 1.8}
FG.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("FG", "").split(",") if "=" in x)})
final_gain(path, FG)
scene_gain(path, S, {"A1": 0.85, "A2": 0.9, "サビ1": 1.1, "サビ2": 1.12, "Cメロ": 0.9, "飾らないサビ": 1.22, "大サビ": 1.25}, only=lambda p: "主役" not in p["role"])
js = load(path); drum_center(js); js["human"] = 0.3; js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0
MIXDB = {"指弾き": -4.7, "ピアノ": 9.0, "ギター": 3.0, "主役": 5.2, "飾り": 0.0, "ベル": 3.0}     # ミックスダウン（サビ1 33+16）で測って決めた: 主役 +0.7・ベース −0.7・ピアノ +4・ベル +3
if VOCAL:
    for _k in ("ギター", "ピアノ", "飾り"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^R:0(\.0*)?$", x))
save(path, js)
if VOCAL:                                                                          # 調声（この曲用）
    from vt3x_lib import backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        if k == "verse":                                     # A: 話すように。裏の短い音は弱く、句の終わりはそっと切る
            if x["pos"] % 1 and L_ <= 0.5: mk += "?"
            if x["tail"] and L_ >= 1: mk += "\\"
        elif k == "pre":                                     # B: 言いたいのに言えない。上がる線をしゃくり、句の終わりはゆらさず置く
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 3: mk += "/"
        elif k == "chorus":                                  # サビ: 句の頭とのばしを強く。高い E5 以上はしゃくって、のばしはゆらす
            if x["midi"] >= 76 and L_ >= 1: mk += "!/"
            elif x["head"]: mk += "!"
            elif L_ <= 0.5 and x["pos"] % 1: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
        elif k == "bridge":                                  # Cメロ: こわいと打ち明ける。弱く、のばしだけゆらす
            if L_ <= 0.6: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 7, "pre": 11, "chorus": 16, "bridge": 12, "outro": 10, "intro": 10, "solo": 8},
                 scoop=0.1, slash=0.32, vib_min_beats=1.5, vib_start=0.45, auto=0.55, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.16, "pre": 0.02, "chorus": 0.12, "bridge": -0.2}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        bump = 0.06 if n_ in ("飾らないサビ", "大サビ") else 0.0             # 飾らないサビは、声もいちばんまっすぐ強く
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.2 if k_ in ("pre", "bridge") else 0.06)
            dyn += [[st, base[k_] + bump + lift - 0.06], [st + 3, base[k_] + bump + lift + 0.06], [st + 7.5, base[k_] + bump + lift]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="clear")
    harmony(path, S, [("大サビ", 0, 8, Key("D", "major", 4))], steps=2, vol=0.28)
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
