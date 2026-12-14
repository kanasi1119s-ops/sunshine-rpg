# U16-14「雪原の地図」（仮）— 2026-12-13 人間「眠らない辞書をに似た曲を、NIKKEバージョンで作りましょう。…各キャラクター事に作りましょう。」→ 4曲め
#   （長い冬をひとりで歩いてきた人。古い道具を大事にし、昔の仲間の足音を胸に、新しい仲間と並んで歩きはじめる）。名前・ゲームの言葉は入れない。歌詞を見せて「よい」。
#   表を見せて「ウィスパー。シンセだけどシンプルなタイプを重ねがけしてみて。」
# 眠れない辞書の曲調（nikke_tone のバンドの音色）。88・ロ短調・転調なし。声はウィスパー1種類。
# 主役のシンセ（この曲だけ）: シンプルな波形を重ねる＝正弦波（体）＋矩形波（芯、やわらかく丸めて小さく）＋細いパルス（1オクターブ上、うすく）。
# この曲だけの音（オリジナルの FX）: ①雪を踏む足音（短いノイズを低い所だけ）②吹雪の風（間奏でゆっくりふくらむ）③焚き火のはぜる音（落ちサビ）④雪の粒（小さな鈴をまばらに）
# 始まり: 足音が一歩ずつ近づき、ピアノの単音 → ギターの分散和音。終わり: 足音が二人分になって並び、ピアノの和音1つで止まる。
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
import nikke_tone as NT
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("99", "u16-14-snow", "雪原の地図（仮）", "Map of the Snowfield", 88, 4, "B", "minor", "眠れない辞書の曲調の歌もの（88・ロ短調・雪の FX）")
NT.setup(S)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3

HOOKC = ["Bm9", "Gmaj9", "Dmaj9", "Asus4"]
AC = ["Bm9", "Bm9", "Gmaj9", "Gmaj9", "Em9", "Em9", "F#m7", "F#m7", "Bm9", "Bm9", "Gmaj9", "Dmaj9", "Em9", "Gmaj9", "Asus4", "A"]
BC = ["Gmaj9", "A", "F#m7", "Bm9", "Gmaj9", "A", "Em9", "F#sus4"]
CHO = ["Dmaj9", "A", "Bm9", "Gmaj9", "Dmaj9", "A", "Gmaj9", "Asus4", "Dmaj9", "A", "Bm9", "Gmaj9", "Em9", "Gmaj9", "Cmaj7", "Asus4"]
CH = {"足音": ["Bm9"],   # v3: 前奏の最初が -18dB → 足音だけの所を1小節にし、ピアノ・ギター・広がりを最初から
      "前奏": HOOKC, "A1": AC, "B1": BC, "サビ1": CHO, "間奏": HOOKC, "B2": BC, "サビ2": CHO,
      "Cメロ": ["Gmaj9", "F#m7", "Em9", "Dmaj9", "Cmaj7", "Bm9", "Gmaj9", "Asus4"], "落ちサビ": CHO[:8], "大サビ": CHO[:15] + ["Dmaj9"],
      "後奏": ["Bm9", "Gmaj9", "Dmaj9", "Dmaj9"]}
KIND = {"足音": "intro", "前奏": "solo", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "B2": "pre", "サビ2": "chorus",
        "Cメロ": "bridge", "落ちサビ": "bridge", "大サビ": "chorus", "後奏": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {11, 1, 2, 4, 6, 7, 9}

# ================= 旋律（歌の高さ）。A は低く語るように、息を長く。サビは1オクターブ近く上がって遠くへ呼びかける =================
M_A = ["R:0.5 F#4:0.5 F#4:0.5 E4:0.5 D4:0.5 E4:0.5 F#4:0.5 B4:0.5", "A4:1 F#4:0.5 E4:0.5 D4:0.5 F#4:1 R:0.5",
       "R:0.5 D4:0.5 D4:0.5 E4:0.5 F#4:0.5 G4:0.5 A4:0.5 B4:0.5", "D5:1 B4:0.5 A4:0.5 F#4:0.5 D4:1 R:0.5",
       "R:0.5 G4:0.5 G4:0.5 F#4:0.5 E4:0.5 F#4:0.5 G4:0.5 B4:0.5", "A4:1 G4:0.5 F#4:0.5 E4:0.5 B3:1 R:0.5",
       "R:0.5 C#4:0.5 E4:0.5 F#4:0.5 A4:0.5 F#4:0.5 E4:0.5 C#4:0.5", "E4:1 F#4:0.5 A4:0.5 C#5:0.5 A4:1 R:0.5",
       "R:0.5 B4:0.5 B4:0.5 A4:0.5 F#4:0.5 A4:0.5 B4:0.5 D5:0.5", "C#5:1 B4:0.5 A4:0.5 B4:0.5 F#4:1 R:0.5",
       "R:1 D5:0.5 D5:0.5 B4:0.5 A4:0.5 B4:0.5 D5:0.5", "E5:1 D5:0.5 C#5:0.5 A4:0.5 F#4:1 R:0.5",
       "R:1 G4:0.5 B4:0.5 D5:0.5 E5:0.5 D5:0.5 B4:0.5", "A4:1 B4:0.5 D5:0.5 F#5:0.5 D5:1 R:0.5",
       "R:1 E5:0.5 D5:0.5 C#5:1 A4:1", "C#5:1.5 B4:0.5 A4:2"]
M_B1 = ["B4:0.5 B4:0.5 A4:0.5 B4:0.5 D5:0.5 E5:0.5 F#5:1", "E5:1 C#5:0.5 A4:0.5 C#5:0.5 E5:0.5 A4:1",
        "A4:0.5 A4:0.5 C#5:0.5 E5:0.5 F#5:0.5 E5:0.5 C#5:1", "D5:1 C#5:0.5 B4:0.5 D5:0.5 F#5:0.5 B4:1",
        "R:1 B4:0.5 D5:0.5 F#5:0.5 G5:0.5 F#5:0.5 D5:0.5", "E5:1 C#5:0.5 E5:0.5 F#5:0.5 E5:1 R:0.5",
        "R:1 G5:1 F#5:1 E5:1", "C#5:1 B4:0.5 A4:0.5 B4:0.5 C#5:1.5"]
M_B2 = ["B4:0.5 B4:0.25 B4:0.25 A4:0.5 B4:0.5 D5:0.5 E5:0.5 F#5:0.5 R:0.5", "E5:1 C#5:0.5 A4:0.5 C#5:0.5 E5:1 R:0.5",
        M_B1[2], "D5:1 C#5:0.5 B4:0.5 D5:0.5 B4:1 R:0.5", "R:0.5 B4:0.5 D5:0.5 F#5:0.5 G5:0.5 F#5:0.5 D5:0.5 B4:0.5",
        "E5:1 C#5:0.5 E5:0.5 F#5:0.5 E5:0.5 C#5:1", M_B1[6], "C#5:1 B4:1 C#5:2"]
C1 = ["A4:0.5 D5:0.5 F#5:1 E5:0.5 D5:1.5", "R:0.5 C#5:0.5 E5:0.5 E5:0.5 F#5:0.5 E5:0.5 C#5:0.5 A4:0.5",
      "D5:1 F#5:0.5 F#5:0.5 E5:0.5 D5:0.5 B4:1", "R:0.5 B4:0.5 D5:0.5 G5:0.5 F#5:0.5 E5:0.5 D5:1",
      "A4:0.5 D5:0.5 F#5:0.5 F#5:0.5 E5:0.5 F#5:0.5 A5:1", "G5:1 F#5:0.5 E5:0.5 C#5:0.5 A4:0.5 C#5:1",
      "R:1 B4:0.5 D5:0.5 G5:1 F#5:1", "F#5:1 E5:0.5 D5:0.5 D5:0.5 E5:1.5",
      "A4:0.5 D5:0.5 F#5:0.5 F#5:0.5 E5:0.5 D5:0.5 E5:1", "R:0.25 C#5:0.25 C#5:0.25 E5:0.25 A5:0.5 G5:0.5 F#5:0.5 E5:0.5 C#5:0.5 E5:0.5",
      "F#5:0.5 F#5:0.25 E5:0.25 D5:0.5 B4:0.5 D5:0.5 F#5:0.5 E5:0.5 R:0.5", "R:0.5 D5:0.5 B4:0.5 D5:0.5 G5:0.5 F#5:0.5 D5:0.5 B4:0.5",
      "G4:0.5 B4:0.5 E5:0.5 E5:0.5 D5:0.5 E5:0.5 G5:1", "F#5:1 D5:0.5 B4:0.5 D5:0.5 B4:0.5 A4:1",
      "R:1 G4:1 C5:1 E5:1", "D5:1 E5:1 D5:0.5 E5:1.5"]
C2 = list(C1)
C2[2] = "D5:1 F#5:0.5 F#5:0.5 E5:0.5 D5:0.5 B4:0.5 D5:0.5"; C2[3] = "R:0.5 B4:0.5 D5:0.5 G5:0.5 F#5:1 D5:1"
C2[5] = "G5:1 F#5:0.5 E5:0.5 C#5:0.5 E5:1.5"; C2[6] = "R:1 B4:0.5 D5:0.5 G5:0.5 F#5:0.5 D5:1"; C2[7] = "F#5:1 E5:1 D5:0.5 E5:1.5"
C2[9] = "R:0.5 C#5:0.5 E5:0.5 A5:0.5 G5:0.5 F#5:0.5 E5:0.5 C#5:0.5"; C2[10] = "F#5:0.5 F#5:0.5 E5:0.5 D5:0.5 B4:0.5 D5:0.5 E5:1"
CB = list(C1)
CB[10] = "R:1 F#5:1 D5:2"; CB[11] = "R:0.5 B4:0.5 D5:0.5 G5:0.5 F#5:1 D5:1"; CB[15] = "D5:1 E5:1 F#5:0.5 D5:1.5"
M_CM = ["R:0.5 B4:0.5 B4:0.5 A4:0.5 B4:0.5 D5:0.5 F#5:0.5 D5:0.5", "C#5:1 A4:0.5 F#4:0.5 A4:0.5 C#5:1 R:0.5",
        "R:1 G4:0.5 B4:0.5 D5:0.5 E5:0.5 B4:1", "A4:1 F#4:0.5 E4:0.5 F#4:2",
        "R:0.5 E4:0.5 G4:0.5 C5:0.5 E5:0.5 D5:0.5 C5:0.5 B4:0.5", "D5:1 C#5:0.5 B4:0.5 D5:0.5 F#5:0.5 E5:1",
        "R:1 D5:1 G5:1 F#5:1", "E5:1 D5:0.5 E5:0.5 A4:2"]
M_OC = ["R:0.5 F#4:0.5 A4:0.5 A4:0.5 F#4:0.5 A4:0.5 D5:0.5 C#5:0.5", "E5:1 C#5:0.5 A4:0.5 C#5:0.5 E5:1 R:0.5",
        "R:0.5 D5:0.5 D5:0.5 B4:0.5 F#4:0.5 B4:0.5 D5:0.5 F#5:0.5", "E5:1 D5:0.5 B4:0.5 D5:0.5 B4:1 R:0.5",
        "R:0.5 F#4:0.5 A4:0.5 D5:0.5 E5:0.5 F#5:0.5 E5:0.5 D5:0.5", "C#5:1 E5:0.5 C#5:0.5 A4:0.5 C#5:1 R:0.5",
        "R:1 B4:1 D5:2", "E5:1 D5:1 E5:0.5 A4:1.5"]
HOOK = ["R:0.5 F#5:0.5 D5:0.5 B4:0.5 C#5:0.5 D5:0.5 F#5:1", "G5:1 F#5:0.5 D5:0.5 B4:1.5 R:0.5",
        "R:0.5 A4:0.5 D5:0.5 F#5:0.5 E5:0.5 D5:0.5 C#5:1", "D5:2 E5:2"]
HOOK2 = ["R:2 F#5:0.5 D5:0.5 B4:1", "R:2 G5:0.5 F#5:0.5 D5:1", HOOK[2], "E5:4"]
def gal(l, k):                                                 # 旋律のリズムを小節ごとに変える（赤い灯の在りかから。雪原の地図: 楓のしおりと 57% → 形を変える）
    t = [[x.split(":")[0], float(x.split(":")[1])] for x in l.split()]
    st = [sum(x[1] for x in t[:j]) for j in range(len(t))]
    mode = k % 4
    if mode == 0:                                              # 駆け足: 拍の頭の 8分2つを 付点8分＋16分（タッ・タ）に（1か所）
        for j in range(len(t) - 1):
            if t[j][0] != "R" and t[j + 1][0] != "R" and t[j][1] == 0.5 and t[j + 1][1] == 0.5 and abs(st[j] % 1) < 1e-6:
                t[j][1], t[j + 1][1] = 0.75, 0.25; break
    elif mode == 1:                                            # 食い: 1拍の音＋8分 → 8分＋1拍（前へつんのめる）
        for j in range(len(t) - 1):
            if t[j][0] != "R" and t[j + 1][0] != "R" and t[j][1] == 1 and t[j + 1][1] == 0.5:
                t[j][1], t[j + 1][1] = 0.5, 1.0; break
        else:
            for j in range(len(t) - 1):
                if t[j][0] != "R" and t[j + 1][0] != "R" and t[j][1] == 0.5 and t[j + 1][1] == 0.5 and abs(st[j] % 1 - 0.5) < 1e-6:
                    t[j][1], t[j + 1][1] = 0.25, 0.75; break
    elif mode == 2:                                            # 16分の前打ち: はじめの休みを 16分 短くして入りを早める／終わりの音を 16分ずらす
        if t[0][0] == "R" and t[0][1] >= 0.5: t[0][1] -= 0.25; t[1][1] += 0.25
        elif len(t) >= 2 and t[-1][0] == "R" and t[-1][1] >= 1 and t[-2][1] >= 0.5: t[-2][1] += 0.25; t[-1][1] -= 0.25
    else:                                                      # 3連の感じ: 8分3つ → 0.5・0.25・0.75（つまずく足どり）
        for j in range(len(t) - 2):
            if all(t[j + q][0] != "R" and t[j + q][1] == 0.5 for q in range(3)):
                t[j][1], t[j + 1][1], t[j + 2][1] = 0.5, 0.25, 0.75; break
    return " ".join(f"{n}:{d:g}" for n, d in t)
def GV(ls, o): return [gal(l, i + o) for i, l in enumerate(ls)]
M_A = GV(M_A, 1); C1 = GV(C1, 2); C2 = GV(C2, 0); CB = GV(CB, 3); M_B1 = GV(M_B1, 1)
MEL = {"足音": ["R:4"], "前奏": HOOK, "A1": M_A, "B1": M_B1, "サビ1": C1, "間奏": HOOK2, "B2": M_B2, "サビ2": C2,
       "Cメロ": M_CM, "落ちサビ": M_OC, "大サビ": CB, "後奏": ["R:4"] * 4}
for _k, _v in MEL.items():
    assert len(_v) == len(CH[_k]), (_k, len(_v))
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1]) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)

CH1 = ["ふりしきる", "ゆきのむこうへ", "きえないひを", "かかげてゆく", "だれもしらない", "ながいたびじ", "わたしが", "おぼえてる"]
LYR = {"A1": ["こごえるかぜに", "せをむけず", "ひとりあるいた", "しろいみち", "おもたいにもつ", "かたにかけ", "ふりむくくせは", "おいてきた",
              "ふるいぶひんを", "ひろいあげ", "みがけばまた", "いきをする", "わすれられた", "ものたちを", "ほうりは", "しない"],
       "B1": ["ほしがながれた", "あのよるから", "かぞえたふゆは", "いくつだろう", "となりにいた", "あしおとは", "いまも", "むねのなか"],
       "サビ1": CH1 + ["いてつくよるも", "ひとりきりのあさも", "ほどけたやくそく", "むすびなおして", "しろいせかいに", "のこすあとを", "いつか", "だれかが"],
       "B2": ["にぎやかなこえに", "かこまれて", "どうしていいか", "わからない", "こぼれたえみを", "かくすように", "えりを", "たてる"],
       "サビ2": ["ふりしきる", "ゆきをかきわけ", "あたらしいてと", "てをつなぐ", "ひえたゆびさき", "あたためて", "もういちど", "あるこう",
               "とおいむかしの", "なかまのうたを", "くちずさむたび", "ほらはるがくる", "しろいせかいに", "のこすあとを", "きみと", "ならべて"],
       "Cメロ": ["おいてゆかれた", "さみしさも", "おいてきた", "いたみも", "ゆきがとけたら", "めぶくばしょに", "みんな", "うめよう"],
       "落ちサビ": ["しずかなよるに", "ひをおこし", "ならんだかげを", "かぞえたら", "ひとつふえてた", "それだけで", "まだ", "あるける"],
       "大サビ": CH1 + ["いてつくよるも", "ひとりきりのあさも", "もう", "さむくない", "しろいせかいに", "つづくあとを", "ともに", "きざもう"]}
BAD = [(_k, _j, _w, len(morae(_w)), sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))) for _k, _v in LYR.items() for _j, _w in enumerate(_v)
       if len(morae(_w)) != sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))]
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
assert not any(("せつげん" in w or "ちず" in w.replace("くちず", "")) for v in LYR.values() for w in v)   # 「くちずさむ」は地図ではない
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)

def phrase(s, mode):
    out = []; pos = 0.0; first = True
    for x in s.split():
        m = _re.match(r"^([A-G][#b]?\d|R):([0-9.]+)([!,_]?)$", x)
        if not m: out.append(x); continue
        n, L, mk = m[1], float(m[2]), m[3]
        if n == "R": out.append(x); pos += L; continue
        on = abs(pos - round(pos)) < 1e-6
        if mode == "chorus" and (first or L >= 1.5): mk = "!"
        elif mode == "soft" and not on: mk = mk or ","
        out.append(f"{n}:{m[2]}{mk}"); pos += L; first = False
    return " ".join(out)
MODE = {"verse": "soft", "pre": "soft", "chorus": "chorus", "intro": "fan", "solo": "fan", "bridge": "soft", "outro": "soft"}

# ================= 楽器 =================
# 主役（この曲だけ）: シンプルな波形の重ねがけ（人間「シンセだけどシンプルなタイプを重ねがけしてみて」）
#   ①正弦波＝体（4.4kHz まで・短いプレート）②矩形波＝芯（-10dB 相当・2.6kHz で丸め、少し左）③細いパルス（25%）＝1オクターブ上のきらめき（うすく・少し右・残響多め）
# v4: 2026-12-14 人間「シンセの音もっと深みが欲しいな。なんか音程というより。音の空間が狭い気がする。」
#   → 3つの波形を左右に大きく広げ（矩形波は左・パルスは右・正弦波は真ん中）、1オクターブ下の小さな正弦波（kfbSub）を奥に足す。
#     残響は大きな部屋（プレートの size を大きく）と広がり（widen）で。エコー（やまびこ）は使わない
# v5: 2026-12-14 人間「シンセだけkawaiiフューチャーベースにしよう」→ シンセだけ Kawaii future bass の音に（バンドとピアノはそのまま）。
#   主役: 声のような Kawaii リード（kfbFormantLead・真ん中）＋明るい矩形波（1オクターブ上・右にうすく）。空間は広く深く（大きなプレート＋widen、エコーなし）
class Pair:
    def __init__(self, a, b): self.a, self.b = a, b; self.role = a.role
    def bar(self, b, s, *k, **kw): self.a.bar(b, s, *k, **kw); self.b.bar(b, shift(s, 1), *k, **kw)
def shift(s, o):
    out = []
    for x in s.split():
        m = _re.match(r"^([A-G][#b]?)(\d)(:.*)$", x)
        out.append(f"{m[1]}{int(m[2]) + o}{m[3]}" if m else x)
    return " ".join(out)
LEAD = Pair(S.track("主役①Kawaii の声のようなリード（真ん中）", "lead", patch="kfbFormantLead", volume=0.085, pan=0.0, reverb=0.4,
                    fx=[{"type": "filter", "kind": "highpass", "freq": 220, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 4800, "q": 0.5},
                        {"type": "hshelf", "freq": 6000, "gain": -3}, {"type": "peq", "freq": 3400, "gain": -1.5, "q": 1.5},   # v7: 高い所が +11dB とがった → 丸める
                        {"type": "plate", "mix": 0.26, "size": 2.6, "tone": -0.2}, {"type": "widen", "mix": 0.4}]),
            S.track("主役②明るい矩形波（1オクターブ上・右）", "lead", patch="kfbSquareLead", volume=0.016, pan=0.45, reverb=0.5,
                    fx=[{"type": "filter", "kind": "highpass", "freq": 700, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 5200, "q": 0.5},
                        {"type": "plate", "mix": 0.34, "size": 3.0, "tone": -0.3}, {"type": "widen", "mix": 0.6}]))
# サビの和音: 厚いスーパーソー（ゆっくり立ち上がる版）を1拍ごとに鳴らしなおして「うねる和音の壁」に。高い所は 6kHz で丸め、左右に大きく
SAW = [S.track(f"Kawaii の和音の壁{i + 1}", "pad", patch="kfbSupersawSwell", volume=0.011, pan=0.0, reverb=0.45,
               fx=[{"type": "filter", "kind": "highpass", "freq": 250, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.5},
                   {"type": "plate", "mix": 0.25, "size": 2.6, "tone": -0.3}, {"type": "widen", "mix": 0.7}]) for i in range(3)]
# プラック: 短い矩形波で和音を駆け上がる「ピロピロピーン」（余韻は残響で。エコーは使わない）
PL = S.track("Kawaii のプラック（矩形波の駆け上がり）", "keys", patch="kfbSquarePluck", volume=0.045, pan=0.2, reverb=0.45,
             fx=[{"type": "filter", "kind": "highpass", "freq": 300, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 4400, "q": 0.5},   # v7: とがり +6.5dB → 丸める
                 {"type": "plate", "mix": 0.32, "size": 2.6, "tone": -0.25}, {"type": "widen", "mix": 0.55}])
KL, KR = NT.piano(S)
# v5: うしろの広がりは Kawaii のきらめくパッド（kfbSparklePad）に。左右は widen で
PAD = [S.track(f"うしろのきらめくパッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.011, pan=0.0, reverb=0.6,
               fx=[{"type": "filter", "kind": "highpass", "freq": 220, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 5000, "q": 0.6},
                   {"type": "plate", "mix": 0.3, "size": 3.0, "tone": -0.3}, {"type": "widen", "mix": 0.6}]) for i in range(3)]
BASS = NT.bass(S)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 2141), G2.Strummer(GR, S, 2142)
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.018, pan=0, reverb=0.3)
# オリジナルの FX ①雪を踏む足音: ノイズの頭だけを、低い所（200〜1.2kHz）に通して「ぎゅっ」と短く
STEP = S.track("FX: 雪を踏む足音", "pad", patch="fxRiser", volume=0.04, pan=-0.2, reverb=0.12,
               fx=[{"type": "filter", "kind": "highpass", "freq": 200, "q": 0.7}, {"type": "filter", "kind": "lowpass", "freq": 1200, "q": 0.8}, {"type": "peq", "freq": 600, "gain": 3, "q": 1.5}])
STEP2 = S.track("FX: もうひとりの足音", "pad", patch="fxRiser", volume=0.035, pan=0.25, reverb=0.14,
                fx=[{"type": "filter", "kind": "highpass", "freq": 240, "q": 0.7}, {"type": "filter", "kind": "lowpass", "freq": 1400, "q": 0.8}])
# ②吹雪の風: 上がっていく音を 300Hz〜2kHz にしぼって、ゆっくり
WIND = S.track("FX: 吹雪の風", "pad", patch="fxRiser", volume=0.02, pan=0, reverb=0.5,
               fx=[{"type": "filter", "kind": "highpass", "freq": 300, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 2000, "q": 0.6}, {"type": "widen", "mix": 0.8}])
# ③焚き火のはぜる音: ノイズの頭を 1.5〜6kHz に通して、ばらばらに短く
FIRE = S.track("FX: 焚き火のはぜる音", "pad", patch="fxRiser", volume=0.02, pan=0.1, reverb=0.2,
               fx=[{"type": "filter", "kind": "highpass", "freq": 1500, "q": 0.8}, {"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.6}])
# ④雪の粒: 小さな鈴を、ゆっくりまばらに（とがる所は 6.5kHz で切る）
SNOW = S.track("FX: 雪の粒", "keys", patch="kfbBrightBells", volume=0.014, pan=-0.1, reverb=0.55,
               fx=[{"type": "filter", "kind": "highpass", "freq": 1200, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 6500, "q": 0.5},
                   {"type": "reverb", "mix": 0.35}, {"type": "widen", "mix": 0.8}])

def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def sh_open(b):
    c = simple(S.chords[b]); return G2.open_shape(c) or G2.low_shape(c, with_third=True)
TRI = [None]
def strum(b, pl, pr, fe=8):
    c = simple(S.chords[b]); TRI[0] = G2.triad(c, TRI[0], top_lo=64, top_hi=75, groups=((2, 3, 4), (3, 4, 5)))
    if pl: SL.bar(b, pl, sh_open(b), feel=fe)
    if pr: SR.bar(b, pr, TRI[0], feel=fe)
def bnote(b, lo=33):
    ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else root(ch); return lo + ((PCX[bn] - lo) % 12)
def bline(b, pat, steps, lo=33):
    ch = S.chords[b]; r = bnote(b, lo)
    cp = {x % 12 for x in voice(ch, 60, 4)}
    ok = {pc for pc in SCL if pc in cp or not any((pc - c) % 12 in (1, 11) for c in cp)} | cp | {r % 12}
    L = [m for m in range(r - 12, r + 25) if m % 12 in ok]; z = L.index(r)
    st = steps.split(); n = pat.count("x") + pat.count("X")
    seq = [L[z - 1] if x == "a" else L[z + int(x)] for x in (st * 16)[:n]]
    it = iter(seq); BASS.bar(b, grid(pat, lambda i: next(it)))
def kl(b, kind):
    r = bnote(b, 45); f = r + 7
    KL.bar(b, {"long": f"{N(r)}:4", "half": f"{N(r)}:2 {N(f)}:2", "skip": f"{N(r)}:0.75 R:0.25 {N(f)}:1 R:0.5 {N(r + 12)}:0.5 {N(f)}:1"}[kind])
def ev(events, total=16):
    """[(16分の位置, midi, 16分の長さ)] → 1小節の文字列"""
    out = []; pos = 0
    for p, m, L in sorted(events):
        if p > pos: out.append(f"R:{(p - pos) / 4:g}")
        L = min(L, total - p); out.append(f"{N(m)}:{L / 4:g}"); pos = p + L
    if pos < total: out.append(f"R:{(total - pos) / 4:g}")
    return " ".join(out)
def tones(b, lo):
    cs = sorted(set(x % 12 for x in voice(S.chords[b], 60, 4)))
    return sorted(lo + ((c - lo) % 12) for c in cs)
def _pl_run_old(b, starts, lo=72, steps=6):
    """泡のプラック: 和音の音を16分で駆け上がり、最後の音だけのばす（ピロピロピーン）"""
    t = tones(b, lo); lad = t + [x + 12 for x in t] + [x + 24 for x in t]; evs = []
    for s0 in starts:
        for k in range(steps):
            p = s0 + k
            if p >= 16: break
            evs.append((p, lad[k], 1 if k < steps - 1 else max(1, min(6, 16 - p))))
    PL.bar(b, ev(evs))
FZR = _rnd.Random(2140)
def pl_run(b, starts, lo=71, steps=6):
    """Kawaii のプラック: 和音の音を16分で駆け上がり、最後の音だけのばす（ピロピロピーン）"""
    t = tones(b, lo); lad = t + [x + 12 for x in t] + [x + 24 for x in t]; evs = []
    for s0 in starts:
        for k in range(steps):
            p = s0 + k
            if p >= 16: break
            evs.append((p, lad[k], 1 if k < steps - 1 else max(1, min(6, 16 - p))))
    PL.bar(b, ev(evs))
def snow(b, dens):
    t = tones(b, 84); evs = []
    for p in range(0, 16, 2):
        if FZR.random() < dens:
            m = FZR.choice(t) + FZR.choice((0, 12)); evs.append((p, m if m <= 98 else m - 12, 2))
    if evs: SNOW.bar(b, ev(evs))
def steps(tr, pat, b):                                      # pat の x の所で一歩（短いノイズ）
    tr.bar(b, grid(pat, lambda i: 57))
def fire(b, dens):
    evs = [(p, 69, 1) for p in range(16) if FZR.random() < dens]
    if evs: FIRE.bar(b, ev(evs))

ST_8 = ("D-u-D-u-D-u-D-u-", "D-u-D---D-u-D-u-")
ST_SP = ("D-------D-u-----", "D---D-------D-u-")
ST_C = ("D---D-u---u-D-u-", "D-u---u-D---D-u-")
ARP = ("0-3-1-4-2-4-3-1-", "1---4-2-3---0-3-", "0---3-1---4-2-3-")
BA = (("x---------------", "0"), ("x-------x-------", "0 4"))
BB = (("x-------x---x---", "0 0 2"), ("x---x---x-------", "0 2 4"))
BCH = (("x-x-x-x-x-x-x-x-", "0 0 0 0 0 0 4 2"), ("x-x-x-x-x-x-x-x-", "0 0 0 0 4 4 2 2"))
LIB = Library(seed=2140)
DR = {}
def fitd(name, n, kind, **c):
    try: DR[name] = LIB.fit(n, kind=kind, bpm=88, sources=["GMD"], **c)
    except Exception: DR[name] = LIB.fit(n, kind=kind, bpm=88, **c)
fitd("B1", 8, "pre", need_ride=True, dynamics="soft"); fitd("B2", 8, "pre", need_ride=True, dynamics="soft")
fitd("サビ1", 16, "chorus"); fitd("サビ2", 16, "chorus"); fitd("間奏", 4, "verse", need_ride=True); fitd("大サビ", 16, "chorus", dynamics="hard")
def crash(bar): return {**bar, "c": "c" + bar["c"][1:]}
WALK = "x-------x-------"

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if VOCAL and n in LYR:
        V.bar(b, ln); LY.bar(b, ln, LYR[n][i])
    elif ln != "R:4":
        LEAD.bar(b, phrase(ln, MODE[kd]))
    if n in DR: put_bar(D, b, DR[n][i])
    if n == "足音":                                         # 足音が近づき、ピアノの単音。2小節めからギターの分散和音
        steps(STEP, WALK, b); held(PAD, b, 59, "?:4"); snow(b, 0.25)
        KR[0].bar(b, "F#5:1.5! D5:1 B4:0.5 C#5:1"); KR[1].bar(b, "F#4:1.5! D4:1 B3:0.5 C#4:1")       # v3: ピアノの単音を1オクターブ下で重ねて、はっきり
        KL.bar(b, f"{N(bnote(b, 38))}:4"); SR.arp(b, "----0-3-1-4-2-3-", sh_open(b))
    elif n == "前奏":                                       # 主役（シンプルな波形の重ね）のフック。足音は続く
        SR.arp(b, ARP[i % 3], sh_open(b)); KL.bar(b, f"{N(bnote(b, 40))}:4"); held(PAD, b, 62, "?:4"); bline(b, *BA[i % 2])
        steps(STEP, WALK, b) if i < 2 else None; snow(b, 0.18)
        if i == 2: put_bar(D, b, dict(k="X.......X.......", s=NO, h=NO, t=NO, c="r...r...r...r..."))
        if last: put_bar(D, b, dict(k="X.......X.......", s="........x.x.X.X.", h=NO, t="............2.3.", c="r...r..."))
    elif n == "A1":                                         # ピアノとギターとベースだけ。後半にキックと、スネアの弱い音（リムのように）
        SR.arp(b, ARP[i % 3], sh_open(b)); bline(b, *BA[i % 2]); kl(b, "long" if i < 8 else "half"); held(PAD, b, 60, "?:4")
        if i >= 8: put_bar(D, b, dict(k="X.........X.....", s="....o.......o...", h=NO, t=NO, c=NO))   # スネアの弱い音（g は使えない → o）
        if i >= 12: held(KR, b, 62, "R:1 ?:1, R:1.5 ?:0.5,")
        snow(b, 0.08)
    elif n in ("B1", "B2"):                                 # ライドが入って少しずつ上る
        SR.arp(b, ARP[(i + 1) % 3], sh_open(b)); strum(b, ST_SP[i % 2] if i >= 4 else None, None); bline(b, *BB[i % 2]); kl(b, "half"); held(PAD, b, 62, "?:4")
        if i == L - 2: RIS.bar(b, "D4:8")
        if i % 2 == 1: pl_run(b, [8], steps=6)                       # v5: B の偶数小節の後半で「ピロピロピーン」
        if last: put_bar(D, b, dict(k="X.......X.......", s="........x.X.X.XX", h=NO, t="............3.4.", c="r...r..........."))
    elif n in ("サビ1", "サビ2", "大サビ"):                    # 8ビートで、雪の中を進むように力強く
        strum(b, ST_8[i % 2], ST_C[(i + 1) % 2]); bline(b, *BCH[i % 2]); kl(b, "half"); held(PAD, b, 64, "?:4")
        held(KR, b, 66, "R:0.5 ?:1, R:0.5 ?:2,"); snow(b, 0.1)
        held(SAW, b, 64, "?:1 ?:1 ?:1 ?:1")                          # v5: Kawaii の和音の壁（1拍ごとにふくらむ）
        if i % 4 == 3: pl_run(b, [10], steps=6)
        if i == 0: put_bar(D, b, crash(DR[n][0]))
        if n == "大サビ" and last:
            SL.bar(b, "D---------------", sh_open(b)); SR.bar(b, "D---------------", TRI[0] or sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:4")
            put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c="c..............."))
    elif n == "間奏":                                       # 主役のフックに吹雪の風
        strum(b, ST_SP[i % 2], None); SR.arp(b, ARP[i % 3], TRI[0] or sh_open(b)); bline(b, *BB[i % 2]); kl(b, "half"); held(PAD, b, 62, "?:4")
        if i == 0: WIND.bar(b, "C4:8")
        snow(b, 0.25); held(SAW, b, 62, "?:2 ?:2")
        if i % 2 == 1: pl_run(b, [8], steps=7)
    elif n == "Cメロ":                                       # ドラムが抜け、ピアノと声だけ。後半でうしろの広がりとベース
        held(KR, b, 62, "?:2, ?:1.5, ?:0.5,") if i % 2 == 0 else held(KR, b, 62, "R:0.5 ?:1.5, ?:2,"); kl(b, "long")
        held(PAD, b, 60, "?:4")                                    # v8: BGM の Cメロの途中で -3dB 下がった → パッドをはじめから、ベースは3小節めから
        if i >= 2: BASS.bar(b, f"{N(bnote(b))}:4")
        if last: RIS.bar(b, "C4:4")
    elif n == "落ちサビ":                                     # 焚き火のはぜる音とピアノ。後半にライドがうすく
        held(KR, b, 62, "?:2, ?:2,"); kl(b, "long"); fire(b, 0.22); held(PAD, b, 62, "?:4")
        if i >= 4: BASS.bar(b, f"{N(bnote(b))}:4"); put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c="r...r...r...r..."))
        if last: put_bar(D, b, dict(k="X.......X.......", s="........x.x.XXXX", h=NO, t="............2.3.", c="r...r..........."))
    elif n == "後奏":                                         # 足音が二人分になって並び、ギターの分散和音とピアノ。最後はピアノの和音1つ
        steps(STEP, WALK, b) if i < 3 else None; steps(STEP2, "----x-------x---", b) if i < 3 else None; snow(b, 0.15)
        if i < 3: SR.arp(b, ARP[i % 3], sh_open(b)); KL.bar(b, f"{N(bnote(b, 40))}:4"); held(PAD, b, 62, "?:4")
        else: held(KR, b, 62, "?:4"); KL.bar(b, f"{N(bnote(b, 38))}:4")
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.desc = ("仮: 眠れない辞書の曲調の NIKKE の曲の4曲め（雪の中を長くひとりで歩いてきた人）。88・ロ短調・転調なし。バンドは辞書と同じ音色、"
          "主役はシンプルな波形の重ねがけ（正弦波＋矩形波＋1オクターブ上の細いパルス）。オリジナルの FX「雪を踏む足音」「吹雪の風」「焚き火のはぜる音」「雪の粒」。"
          "足音とピアノの単音で始まり、最後は足音が二人分になって並び、ピアノの和音1つで止まる。自作")
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, final_gain, scene_gain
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
save(path, js)
FG = {"足音": 2.6, "前奏": 2.2, "A1": 2.6, "B1": 2.3, "サビ1": 1.9, "間奏": 2.1, "B2": 2.3, "サビ2": 2.0, "Cメロ": 3.0, "落ちサビ": 2.7, "大サビ": 2.0, "後奏": 2.6}
FG.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("FG", "").split(",") if "=" in x)})
final_gain(path, FG)
scene_gain(path, S, {"A1": 0.9, "サビ1": 1.15, "サビ2": 1.18, "落ちサビ": 0.95, "大サビ": 1.25}, only=lambda p: "主役" not in p["role"])
scene_gain(path, S, {"足音": 2.0})
js = load(path); drum_center(js); js["human"] = 0.35; js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0
MIXDB = {"指弾き": -5.5, "ピアノ": 1.0,   # v3: ミックスダウンでベース -1.3〜-1.6dB → 台本に書き戻す
          "ギター": -1.5, "主役": 1.5, "Kawaii の和音": -1.0, "Kawaii のプラック": -0.5, "FX: 雪を踏む": 3.0, "FX: もうひとり": 3.0, "FX: 吹雪": 1.0, "FX: 焚き火": 1.0, "FX: 雪の粒": 0.0, "うしろ": -0.5, "上がっていく": -0.6}
if VOCAL:
    for _k in ("ギター", "ピアノ", "うしろ"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
save(path, js)
if VOCAL:                                                                          # 調声（この曲用）: ウィスパーの声で、近く静かに語る。A は息を長く、サビは遠くへ呼びかけるように少し強く、のばしをゆらす
    from vt3x_lib import backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        if k == "verse":                                     # v7（人間らしさ）: 裏の短い音は軽く、4度以上の跳び上がりはしゃくり、句の終わりの長い音は少し下げて投げる
            if L_ <= 0.5 and x["pos"] % 1: mk += "?"
            if up and x["midi"] >= x["prev"] + 4: mk += "/"
            if x["tail"] and L_ >= 1: mk += "\\"
        elif k == "pre":
            if L_ >= 1: mk += "~"
            if up and x["midi"] >= x["prev"] + 3: mk += "/"
        elif k == "chorus":
            if x["head"]: mk += "!"
            elif up and x["midi"] >= x["prev"] + 5: mk += "/"
            if x["tail"] and L_ >= 1.5: mk += "~"
        elif k == "bridge":
            if L_ <= 0.6: mk += "?"
            if x["tail"] and L_ >= 1.3: mk += "~"
        return mk
    remark(path, S, tune)
    # v7: 2026-12-14 人間「テトさんの声も調整して人間らしさも入れて欲しいな」
    #   humanPitch＝音が移るとき、ねらった高さを少し行き過ぎてから落ち着く（人の声の高さのゆれ）／legato＝前の音の母音から次の音へ少し重ねてなめらかに／
    #   glide＝高さの移り方を少しゆっくり／vibratoRate＝ビブラートを少しゆっくり（5.0）・深さは場面で変える／auto＝機械的な音程の補正を弱める（0.55→0.4）／吐息は入れない
    vocal_polish(path, S, {"verse": 8, "pre": 12, "chorus": 16, "bridge": 10, "outro": 10, "intro": 10, "solo": 8},
                 scoop=0.2, slash=0.45, vib_min_beats=1.25, vib_start=0.4, auto=0.4, breaths=0.0, head_fade=0.05,
                 humanPitch=0.55, legato=0.035, glide=1.25, vibratoRate=5.0)
    base = {"verse": -0.12, "pre": -0.04, "chorus": 0.1, "bridge": -0.2}
    dyn = []; _hr = _rnd.Random(2147)                      # v7: 句（2小節）ごとに大きさの山。のばす所へ向かって少しふくらみ、句の終わりは少しおさえる。句ごとに少しずつちがう
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base or n_ not in LYR: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.18 if k_ in ("pre", "bridge") else 0.06); w = _hr.uniform(-0.03, 0.03)
            dyn += [[st, base[k_] + lift - 0.07 + w], [st + 2.5, base[k_] + lift + 0.05 + w], [st + 4.5, base[k_] + lift + 0.08 + w], [st + 7.5, base[k_] + lift - 0.05 + w]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="whisper")
    harmony(path, S, [("大サビ", 8, 15, Key("B", "minor", 4))], steps=2, vol=0.22)
    sing_ends(path, S, human=0.75)   # v7: 句の終わりの離し方を、人がそれぞれちがう長さで離すように
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
# v8: 2026-12-14 人間「雪原の地図声高すぎるかも」→ 曲全体を3半音下げる（ロ短調 → 嬰ト短調。サビの最高音 A5 → F#5）。ドラムはそのまま
KEYSHIFT = int(_os.environ.get("KEYSHIFT", "-3"))
if KEYSHIFT:
    _NM = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}
    _SH = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
    def _tp(tok):
        m = _re.match(r"^([A-G][#b]?)(-?\d)(.*)$", tok)
        if not m: return tok
        v = (int(m[2]) + 1) * 12 + _NM[m[1]] + KEYSHIFT
        return f"{_SH[v % 12]}{v // 12 - 1}{m[3]}"
    DRUMI = {"kick", "snare", "hihat", "crash", "tom", "cowbell", "rotoTom", "cajon", "drums"}
    js = load(path)
    for p_ in js["parts"]:
        if p_.get("instrument") in DRUMI: continue
        p_["notes"] = " ".join(_tp(t) for t in p_.get("notes", "").split())
    for v_ in js.get("vocals", []):
        v_["notes"] = " ".join(_tp(t) for t in v_.get("notes", "").split())
    js["key"] = "G#"; save(path, js)
    print(f"  曲全体を {KEYSHIFT} 半音うつした（ドラム以外・歌も）")
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and not p_.get("role", "").startswith("歌の役")]    # 主役①も正弦波（kfbSineLead）なので、歌の役（仮の声）だけを名前で消す
save(path, js)
