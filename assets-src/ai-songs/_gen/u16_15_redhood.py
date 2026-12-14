# U16-15「緋色のしんがり」（仮）— 2026-12-13 人間「眠らない辞書をに似た曲を、NIKKEバージョンで作りましょう。…各キャラクター事に作りましょう。」→ 5曲め
#   （にぎやかで笑い声の大きい人が、仲間を先に行かせて、いちばん後ろに残る）。名前・ゲームの言葉は入れない。歌詞と表を見せて「良い。」
#   人間「辞書主体でシンセはkawaiiフューチャーベース。中身にFXも追加して」
# 眠れない辞書が主体（バンドとピアノは nikke_tone）。シンセだけ Kawaii future bass。138・ハ短調・転調なし。声はクリア1種類（人間らしさの調声）。
# この曲だけの音（オリジナルの FX・曲の中に重ねる）: ①赤い布のはためき ②燃える火の粒 ③夜明けの光（逆回しでふくらむ）④食い止める一打（低い808・タム・大きな残響）⑤Kawaii の声のかけら
# 始まり: ドラムだけのフィルと布のはためき → スーパーソーの壁がふくらんで全員。終わり: 楽器が1つずつ抜けていき（ドラム→ベース→ギター）、和音の壁と布のはためきだけが残って消える。
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
import nikke_tone as NT
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("99", "u16-15-redhood", "緋色のしんがり（仮）", "Scarlet Rearguard", 138, 4, "C", "minor", "眠れない辞書の曲調＋Kawaii のシンセ（138・ハ短調）")
NT.setup(S)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.32

HOOKC = ["Cm9", "Abmaj9", "Ebmaj9", "Bbsus4", "Cm9", "Abmaj9", "Fm9", "Gsus4"]
AC = ["Cm9", "Cm9", "Abmaj9", "Abmaj9", "Ebmaj9", "Ebmaj9", "Bbsus4", "Bb", "Fm9", "Fm9", "Cm9", "Cm9", "Abmaj9", "Bb", "Gsus4", "G"]
BC = ["Abmaj9", "Bb", "Gm7", "Cm9", "Abmaj9", "Bb", "Fm9", "Gsus4"]
CHO = ["Ebmaj9", "Bb", "Cm9", "Abmaj9", "Ebmaj9", "Bb", "Abmaj9", "Bbsus4", "Ebmaj9", "Bb", "Cm9", "Gm7", "Abmaj9", "Fm9", "Abmaj9", "Bbsus4"]
CH = {"ドラム": ["Cm9"] * 2, "前奏": HOOKC, "A1": AC, "B1": BC, "サビ1": CHO, "間奏": HOOKC * 2, "B2": BC, "サビ2": CHO, "ソロ": CHO[:8],
      "Cメロ": ["Fm9", "Gm7", "Abmaj9", "Ebmaj9", "Fm9", "Gm7", "Abmaj9", "Gsus4"], "落ちサビ": CHO[:8], "ため": ["Abmaj9", "Bbsus4"],
      "大サビ": CHO[:15] + ["Ebmaj9"], "後奏": HOOKC}
KIND = {"ドラム": "intro", "前奏": "solo", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "B2": "pre", "サビ2": "chorus", "ソロ": "solo",
        "Cメロ": "bridge", "落ちサビ": "bridge", "ため": "pre", "大サビ": "chorus", "後奏": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {0, 2, 3, 5, 7, 8, 10}

M_A = ["C5:0.5 C5:0.5 Bb4:0.5 G4:0.5 Bb4:0.5 C5:0.5 Eb5:1", "D5:0.5 C5:0.5 G4:1 R:0.5 Bb4:0.5 C5:1",
       "Eb5:0.5 Eb5:0.5 C5:0.5 Ab4:0.5 C5:0.5 Eb5:0.5 G5:1", "F5:0.5 Eb5:0.25 Eb5:0.25 C5:0.5 Bb4:0.5 C5:0.5 Eb5:0.5 C5:0.5 R:0.5",
       "R:0.5 Bb4:0.25 Bb4:0.25 Eb5:0.5 D5:0.5 Eb5:0.5 F5:0.5 G5:0.5 F5:0.5", "Eb5:0.5 D5:0.5 Bb4:1 R:0.5 C5:0.5 D5:0.5 Eb5:0.5",
       "F5:0.5 F5:0.5 Eb5:0.5 Bb4:0.5 C5:0.5 Eb5:0.5 F5:1", "D5:0.5 Bb4:0.5 F4:1 R:0.5 Bb4:0.5 D5:1",
       "R:0.5 Ab4:0.25 Ab4:0.25 C5:0.5 Ab4:0.5 C5:0.5 Eb5:0.5 F5:0.5 Eb5:0.5", "G5:0.5 F5:0.5 Eb5:1 R:0.5 C5:0.5 Eb5:1",
       "Eb5:0.5 Eb5:0.5 D5:0.5 C5:0.5 D5:0.5 Eb5:0.5 G5:1", "F5:0.5 Eb5:0.5 C5:1 R:0.5 Bb4:0.5 C5:0.5 D5:0.5",
       "C5:0.5 C5:0.5 Eb5:0.5 G5:0.5 F5:0.5 Eb5:0.5 C5:1", "D5:0.5 F5:0.5 D5:1 R:0.5 Bb4:0.5 C5:1",
       "R:1 G4:0.5 C5:0.5 D5:2", "B4:1 D5:1 G5:2"]
M_B1 = ["C5:1 Eb5:1 G5:1 F5:0.5 Eb5:0.5", "D5:1 F5:0.5 D5:0.5 Bb4:0.5 C5:0.5 D5:1", "Bb4:1 D5:1 F5:1 D5:0.5 Bb4:0.5",
        "C5:1 Eb5:0.5 D5:0.5 C5:0.5 Bb4:0.5 C5:1", "C5:0.5 Eb5:0.5 G5:1 F5:0.5 Eb5:0.5 C5:0.5 Eb5:0.5", "F5:1 D5:1 Bb4:1 C5:0.5 D5:0.5",
        "R:1 Ab4:0.5 C5:0.5 F5:1 Eb5:1", "G5:1 F5:0.5 D5:0.5 C5:1 D5:1"]
M_B2 = ["C5:0.5 Eb5:0.5 G5:1 F5:0.5 Eb5:0.5 C5:0.5 Eb5:0.5", "D5:1 F5:1 D5:1 Bb4:0.5 C5:0.5", "Bb4:0.5 D5:0.5 F5:1 D5:0.5 F5:0.5 G5:0.5 F5:0.5",
        "Eb5:1 D5:1 C5:1 Bb4:0.5 C5:0.5", M_B1[4], M_B1[5], M_B1[6], "G5:1.5 F5:0.5 D5:2"]
C1 = ["Bb4:0.5 Eb5:0.5 G5:1 F5:0.5 Eb5:1.5", "R:0.5 D5:0.5 F5:0.5 F5:0.5 G5:0.5 F5:0.5 D5:1",
      "G5:0.5 G5:0.5 F5:0.5 Eb5:0.5 D5:0.5 Eb5:0.5 C5:1", "R:0.5 C5:0.5 Eb5:0.5 Ab5:0.5 G5:0.5 F5:0.5 Eb5:1",
      "Bb4:0.5 Eb5:0.5 G5:0.5 G5:0.5 F5:0.5 Eb5:0.5 F5:1", "F5:1 D5:0.5 F5:0.5 G5:0.5 F5:0.5 D5:1",
      "R:1 C5:0.5 Eb5:0.5 G5:1 F5:1", "F5:1 Eb5:0.5 F5:0.5 Bb4:0.5 Eb5:1.5",
      "R:0.25 Bb4:0.25 Bb4:0.25 Eb5:0.25 G5:0.5 F5:0.5 Eb5:0.5 F5:0.5 G5:0.5 Eb5:0.5", "F5:1 D5:0.5 Bb4:0.5 C5:0.5 D5:1.5",
      "Eb5:0.5 Eb5:0.5 G5:0.5 Eb5:0.5 D5:0.5 C5:0.5 Eb5:1", "R:0.5 Bb4:0.5 D5:0.5 F5:0.5 G5:0.5 F5:0.5 D5:0.5 Bb4:0.5",
      "C5:1 Eb5:1 Ab5:1 G5:0.5 Eb5:0.5", "F5:1 Eb5:0.5 C5:0.5 Ab4:0.5 C5:0.5 Eb5:1",
      "R:1 Eb5:0.5 G5:0.5 Ab5:1 G5:1", "G5:0.5 F5:0.5 Eb5:0.5 Bb4:0.5 Eb5:0.5 F5:1.5"]
C2 = list(C1)
C2[4] = "Bb4:0.5 Eb5:0.5 G5:0.5 G5:0.25 F5:0.25 F5:0.5 Eb5:0.5 F5:1"; C2[8] = "R:0.5 Bb4:0.25 Bb4:0.25 Eb5:0.5 G5:0.5 F5:0.5 Eb5:0.5 F5:0.5 G5:0.5"
C2[10] = "Eb5:0.5 Eb5:0.5 G5:0.5 Eb5:0.5 D5:0.5 C5:1.5"; C2[11] = "R:0.5 Bb4:0.5 D5:0.5 F5:0.5 G5:1 F5:1"
C2[12] = "C5:1 Eb5:0.5 G5:0.5 Ab5:1 G5:0.5 Eb5:0.5"; C2[13] = "F5:1 Eb5:0.5 C5:0.5 Ab4:1 C5:1"
C2[14] = "R:0.5 C5:0.5 Eb5:0.5 G5:0.5 Ab5:1 G5:1"; C2[15] = "F5:1 Eb5:0.5 F5:0.5 Bb4:2"
CB = list(C1)
CB[14] = "R:1 Eb5:1 G5:1 Ab5:1"; CB[15] = "G5:1 F5:0.5 Eb5:0.5 D5:0.5 Eb5:1.5"
M_CM = ["R:2 C5:1 Ab4:1", "Bb4:1 D5:0.5 Bb4:0.5 G4:0.5 F4:1 R:0.5", "R:0.5 Ab4:0.5 C5:0.5 C5:0.5 Eb5:0.5 C5:0.5 Ab4:0.5 G4:0.5",
        "G4:1 Bb4:0.5 Eb5:0.5 D5:0.5 Bb4:1 R:0.5", "R:0.5 F4:0.5 Ab4:0.5 C5:0.5 C5:0.5 Eb5:0.5 C5:0.5 Ab4:0.5",
        "Bb4:0.5 Bb4:0.5 D5:0.5 F5:0.5 D5:0.5 Bb4:0.5 G4:1", "R:0.5 C5:0.5 Eb5:0.5 G5:0.5 F5:0.5 Eb5:0.5 C5:1", "D5:2 G4:2"]
M_OC = ["R:1 G4:0.5 Bb4:0.5 Eb5:0.5 D5:0.5 Bb4:1", "D5:1 F5:0.5 D5:0.5 C5:0.5 Bb4:1 R:0.5", "R:1 C5:0.5 Eb5:0.5 G5:1 F5:1",
        "F5:1 Eb5:0.5 C5:0.5 Eb5:0.5 C5:0.5 Ab4:1", "R:0.5 Bb4:0.5 Eb5:0.5 G5:0.5 F5:0.5 Eb5:0.5 D5:1", "D5:1 F5:0.5 D5:0.5 Bb4:0.5 C5:1.5",
        "R:1 C5:1 Eb5:1 G5:1", "F5:1 Eb5:1 F5:0.5 Bb4:1.5"]
HOOK = ["R:0.5 G5:0.25 Eb5:0.25 C5:0.5 D5:0.5 Eb5:0.5 G5:0.5 F5:1", "R:0.5 Ab5:0.5 G5:0.25 Eb5:0.25 C5:0.5 Eb5:1 R:1",
        "R:0.5 Bb5:0.25 G5:0.25 Eb5:0.5 F5:0.5 G5:0.5 Bb5:0.5 G5:1", "F5:1.5 Eb5:0.5 F5:2",
        "R:0.5 G5:0.25 Eb5:0.25 C5:0.5 D5:0.5 Eb5:0.5 G5:0.5 C6:1", "R:0.5 Ab5:0.5 G5:0.25 Eb5:0.25 C5:0.5 Eb5:1 R:1",
        "R:0.5 Ab5:0.25 F5:0.25 C5:0.5 Eb5:0.5 F5:0.5 Ab5:0.5 G5:1", "G5:2 F5:0.5 D5:1.5"]
INTER = ["R:2 G5:0.25 Eb5:0.25 C5:0.5 D5:1", "R:4", "R:2 Ab5:0.25 Eb5:0.25 C5:0.5 Eb5:1", "R:4", "R:2 Bb5:0.25 G5:0.25 Eb5:0.5 F5:1", "R:4",
         "R:2 Ab5:0.25 F5:0.25 C5:0.5 Eb5:1", "G5:4"] + HOOK
SOLO = ["R:0.5 Bb5:0.5 G5:0.5 Eb5:0.5 F5:1 R:1", "R:2 D5:0.5 F5:0.5 Bb5:1", "C6:0.5 G5:0.5 Eb5:1 R:2", "R:0.5 C5:0.5 Eb5:0.5 Ab5:0.5 G5:1 Eb5:1",
        "G5:1 F5:0.5 Eb5:0.5 R:2", "R:0.5 D5:0.5 F5:0.5 Bb5:0.5 Ab5:1 F5:1", "R:2 Eb5:0.5 G5:0.5 C6:1", "Bb5:2 F5:2"]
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
M_A = GV(M_A, 3); C1 = GV(C1, 1); C2 = GV(C2, 2); CB = GV(CB, 1)   # 雪原の地図と旋律のリズムが 56% → 形を変える
MEL = {"ドラム": ["R:4"] * 2, "前奏": HOOK, "A1": M_A, "B1": M_B1, "サビ1": C1, "間奏": INTER, "B2": M_B2, "サビ2": C2, "ソロ": SOLO,
       "Cメロ": M_CM, "落ちサビ": M_OC, "ため": ["R:4"] * 2, "大サビ": CB, "後奏": ["R:4"] * 8}
for _k, _v in MEL.items():
    assert len(_v) == len(CH[_k]), (_k, len(_v))
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1]) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)

CH1 = ["もえあがれ", "あかいずきん", "よあけのそらを", "こがすほどに", "なきがおなんて", "にあわないよ", "えがおで", "さよならを"]
CH1b = ["とおくなるせなかを", "おわないで", "ここはわたしが", "くいとめるから", "いつかまた", "あえるひまで"]
LYR = {"A1": ["かぜにあおられ", "あかいぬの", "わらいごえなら", "だれよりおおきい", "ころんだなかまの", "うでをひいて", "どろだらけでも", "まえをむく",
              "まもりたいものが", "おおすぎて", "りょうてじゃとても", "たりないけど", "せなかにぜんぶ", "しょいこんで", "はしり", "だすの"],
       "B1": ["ふりむけば", "みんながいて", "それだけで", "つよくなれた", "さいごにのこる", "やくめなら", "わたしが", "ひきうける"],
       "サビ1": CH1 + CH1b + ["そのてを", "はなさないで"],
       "B2": ["やくそくのうた", "くちずさむ", "かすれたこえで", "くりかえす", "とどくかなんて", "わからない", "それでも", "うたう"],
       "サビ2": ["もえあがれ", "あかいずきん", "こごえるよるを", "てらすように", "こぼれたなみだは", "かぜにあずけ", "まぶしく", "ゆれていて",
               "のこされたひびを", "だきしめて", "きみはきみの", "みちをゆけ", "どこにいても", "ここにいる", "むねのひは", "きえない"],
       "Cメロ": ["ねえ", "おぼえてる", "はじめてくんだ", "あのあさを", "にぎやかすぎて", "うるさいほどの", "たからものの", "ひび"],
       "落ちサビ": ["さよならは", "いわないよ", "またねと", "てをふるだけ", "あかいぬのが", "ほどけても", "ここに", "いるから"],
       "大サビ": CH1 + CH1b + ["いつも", "ほほえんで"]}
BAD = [(_k, _j, _w, len(morae(_w)), sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))) for _k, _v in LYR.items() for _j, _w in enumerate(_v)
       if len(morae(_w)) != sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))]
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
assert not any(("ひいろ" in w or "しんがり" in w) for v in LYR.values() for w in v)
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

# ================= 楽器（バンドとピアノは辞書の音色・シンセは Kawaii future bass・空間は広く深く、エコーなし・高い所は最初から丸める） =================
class Pair:
    def __init__(self, a, b): self.a, self.b = a, b; self.role = a.role
    def bar(self, b, s, *k, **kw): self.a.bar(b, s, *k, **kw); self.b.bar(b, shift(s, 1), *k, **kw)
def shift(s, o):
    out = []
    for x in s.split():
        m = _re.match(r"^([A-G][#b]?)(\d)(:.*)$", x)
        out.append(f"{m[1]}{int(m[2]) + o}{m[3]}" if m else x)
    return " ".join(out)
LEAD = Pair(S.track("主役①Kawaii の声のようなリード（真ん中）", "lead", patch="kfbFormantLead", volume=0.08, pan=0.0, reverb=0.4,
                    fx=[{"type": "filter", "kind": "highpass", "freq": 220, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 4800, "q": 0.5},
                        {"type": "hshelf", "freq": 6000, "gain": -3}, {"type": "peq", "freq": 3400, "gain": -1.5, "q": 1.5},
                        {"type": "plate", "mix": 0.26, "size": 2.6, "tone": -0.2}, {"type": "widen", "mix": 0.4}]),
            S.track("主役②明るい矩形波（1オクターブ上・右）", "lead", patch="kfbSquareLead", volume=0.014, pan=0.45, reverb=0.5,
                    fx=[{"type": "filter", "kind": "highpass", "freq": 700, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 5000, "q": 0.5},
                        {"type": "plate", "mix": 0.34, "size": 3.0, "tone": -0.3}, {"type": "widen", "mix": 0.6}]))
SAW = [S.track(f"Kawaii の和音の壁{i + 1}", "pad", patch="kfbSupersawSwell", volume=0.011, pan=0.0, reverb=0.45,
               fx=[{"type": "filter", "kind": "highpass", "freq": 250, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 5600, "q": 0.5},
                   {"type": "plate", "mix": 0.25, "size": 2.6, "tone": -0.3}, {"type": "widen", "mix": 0.7}]) for i in range(3)]
KEYS = [S.track(f"キーボードの和音（エレピ{_k + 1}）", "keys", patch="kfbDxGlassEp", volume=0.05, pan=0.2, reverb=0.45,
             fx=[{"type": "filter", "kind": "highpass", "freq": 300, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 4400, "q": 0.5},
                 {"type": "plate", "mix": 0.32, "size": 2.6, "tone": -0.25}, {"type": "widen", "mix": 0.55}]) for _k in range(3)]
PL = KEYS[0]
CHOP = S.track("FX: Kawaii の声のかけら", "lead", patch="kfbFormantLead", volume=0.05, pan=-0.3, reverb=0.4,
               fx=[{"type": "filter", "kind": "highpass", "freq": 300, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 4800, "q": 0.5},
                   {"type": "hshelf", "freq": 6000, "gain": -3}, {"type": "plate", "mix": 0.3, "size": 2.4, "tone": -0.2}, {"type": "widen", "mix": 0.5}])
PAD = [S.track(f"うしろのきらめくパッド{i + 1}", "pad", patch="kfbSparklePad", volume=0.011, pan=0.0, reverb=0.6,
               fx=[{"type": "filter", "kind": "highpass", "freq": 220, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 5000, "q": 0.6},
                   {"type": "plate", "mix": 0.3, "size": 3.0, "tone": -0.3}, {"type": "widen", "mix": 0.6}]) for i in range(3)]
KL, KR = NT.piano(S)
BASS = NT.bass(S)
GL, GR = NT.guitars(S, sample=11)   # 2026-12-14 人間「ラピはギター参考の音3、レッドフードは11をつかってみて」
TECH = _os.environ.get("TECH") == "1"   # 2026-12-14 人間「参考の1から11を使う場合はギターサウンドにカッティング、チョーキング、スライドを入れたバージョンも作ってみて」
LG = NT.tech_lead(S, 11) if TECH else None
SL, SR = G2.Strummer(GL, S, 2151), G2.Strummer(GR, S, 2152)
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.018, pan=0, reverb=0.3)
# ①赤い布のはためき: ノイズの頭を 400Hz〜3kHz に通し、16分でばらばらに（風にあおられる布）
FLAG = S.track("FX: 赤い布のはためき", "pad", patch="fxRiser", volume=0.022, pan=0.0 if _os.environ.get("TECH") == "1" else -0.35, reverb=0.25,   # テクニック版は真ん中（15 チャンネルに収める）
               fx=[{"type": "filter", "kind": "highpass", "freq": 400, "q": 0.8}, {"type": "filter", "kind": "lowpass", "freq": 3000, "q": 0.7}, {"type": "widen", "mix": 0.6}])
# ②燃える火の粒: 高い鈴の粒が下から舞い上がる（とがる所は 6.5kHz で切る）
EMBER = S.track("FX: 燃える火の粒", "keys", patch="kfbBrightBells", volume=0.016, pan=0.25, reverb=0.5,
                fx=[{"type": "filter", "kind": "highpass", "freq": 1200, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": 6500, "q": 0.5},
                    {"type": "reverb", "mix": 0.3}, {"type": "widen", "mix": 0.8}])
# ③夜明けの光: 逆回しでふくらむ音（空間系の残響で）
DAWN = S.track("FX: 夜明けの光", "guitar", patch="kfbReverseSwell", volume=0.03, pan=0, reverb=0.4, modulate=False,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 4500, "q": 0.6}, {"type": "plate", "mix": 0.35, "size": 3.0, "tone": -0.3}, {"type": "widen", "mix": 0.7}])
# ④食い止める一打: 低い808（大きな残響）
IMP = S.track("FX: 食い止める一打", "bass", patch="sub808", volume=0.05, pan=0, reverb=0.5,
              fx=[{"type": "filter", "kind": "lowpass", "freq": 450, "q": 0.6}, {"type": "plate", "mix": 0.35, "size": 3.0, "tone": -0.4}, {"type": "reverb", "mix": 0.3}])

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
    if TECH and pr and S.scene_of(b)[3] == "chorus":                   # テクニック版: サビの右のギターはカッティング（16分で振り、ブラッシングの「チャッ」を混ぜる）
        if pl: SL.bar(b, pl, sh_open(b), feel=fe)
        SR.bar(b, NT.CUT[b % 2], TRI[0], feel=16); return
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
KRND = _rnd.Random(1515)
KEYPAT = [[(0, 3), (6, 2), (10, 4)], [(2, 2), (6, 2), (12, 4)], [(0, 6), (10, 2), (14, 2)],
          [(3, 3), (8, 4), (14, 2)], [(0, 2), (4, 2), (11, 5)], [(6, 4), (12, 4)]]
def pl_run(b, starts, lo=64, steps=6):
    """v4: 2026-12-14 人間「ぴろりろりろーって音あまりいらないかな。パターン化されてるから。」「キーボードの和音とかならありだけどね。」
    → 駆け上がりをやめ、キーボードの和音（エレピ系）を休符まじりで置く。リズムは小節ごとにくじで変える"""
    v = sorted(voice(S.chords[b], lo, len(KEYS))); pat = KRND.choice(KEYPAT)
    for j, t in enumerate(KEYS): t.bar(b, ev([(p, v[j], min(L, 16 - p)) for p, L in pat]))
FZR = _rnd.Random(2150)
def flag(b, dens):
    evs = [(p, 57 + FZR.choice((0, 2, 4)), 1) for p in range(16) if FZR.random() < dens]
    if evs: FLAG.bar(b, ev(evs))
def ember(b, dens):
    t = tones(b, 84); evs = []
    for p in range(16):
        if FZR.random() < dens * (0.5 + p / 24):
            m = t[min(len(t) - 1, p * len(t) // 16)] + (12 if p >= 8 else 0); evs.append((p, m if m <= 98 else m - 12, 1))
    if evs: EMBER.bar(b, ev(evs))
def chop(b, pos=10):                                       # 声のかけら: 和音のいちばん上の音を16分で2つ（ちょん、ちょん）
    t = tones(b, 72); CHOP.bar(b, ev([(pos, t[-1], 1), (pos + 2, t[-2], 1)]))
def impact(b): IMP.bar(b, "C1:4")
if TECH:                                                   # テクニック版はリードギターの分だけ 15 チャンネルをこえる → 声のかけらを休む（リードギターがその役をする）
    def chop(b, pos=10): return

ST_8 = ("D-u-D-u-D-u-D-u-", "D-u-D---D-u-D-u-")
ST_SP = ("D-------D-u-----", "D---D-------D-u-")
ST_C = ("D---D-u---u-D-u-", "D-u---u-D---D-u-")
ARP = ("0-3-1-4-2-4-3-1-", "1---4-2-3---0-3-", "0---3-1---4-2-3-")
# ベース（満開ボリュームの「8分の根音」と 78% 似ていた → 休符と食い、オクターブの跳ねで形を変える）
BA = (("x--x--x-x--x-x--", "0 0 7 0 0 4 2"), ("x--x--x---x-x-x-", "0 0 4 0 7 4 2"))
BB = (("x-------x-------", "0 2"), ("x-----x-x-------", "0 4 2"))
BCH = (("x--x--x-x--x--x-", "0 7 0 0 7 4 2"), ("x-xx--x---x-x--x", "0 0 7 4 0 2 4 7"))
LIB = Library(seed=2150)
DR = {}
def fitd(name, n, kind, **c):
    try: DR[name] = LIB.fit(n, kind=kind, bpm=138, sources=["GMD"], **c)
    except Exception: DR[name] = LIB.fit(n, kind=kind, bpm=138, **c)
fitd("前奏", 8, "chorus", energy=(0.5, 0.8)); fitd("A1", 16, "verse"); fitd("B1", 8, "pre", feel="half"); fitd("B2", 8, "pre", feel="half")
fitd("サビ1", 16, "chorus"); fitd("サビ2", 16, "chorus"); fitd("間奏", 16, "verse", need_ride=True); fitd("ソロ", 8, "chorus", energy=(0.55, 0.85))
fitd("大サビ", 16, "chorus", dynamics="hard"); fitd("後奏", 8, "chorus", energy=(0.5, 0.7), end_fill=False)
def crash(bar): return {**bar, "c": "c" + bar["c"][1:]}

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if VOCAL and n in LYR:
        V.bar(b, ln); LY.bar(b, ln, LYR[n][i])
    elif ln != "R:4":
        LEAD.bar(b, phrase(ln, MODE[kd]))
    if n in DR and n != "後奏": put_bar(D, b, DR[n][i])
    if n == "ドラム":                                       # ドラムだけのフィルと布のはためき → 2小節めでスーパーソーの壁がふくらむ
        put_bar(D, b, (dict(k="X.......X.......", s="....X.......X.x.", h="x.x.x.x.x.x.x.x.", t=NO, c=NO),
                       dict(k="X.......X.......", s="X.x.X.x.XxXxXXXX", h=NO, t="........1.1.2.3.", c=NO))[i])
        flag(b, 0.35)
        if i == 1: held(SAW, b, 64, "?:4"); RIS.bar(b, "C4:4")
    elif n == "前奏":                                       # Kawaii のリードのフック。頭で全員と夜明けの光
        strum(b, ST_8[i % 2], None); bline(b, *BCH[i % 2]); kl(b, "half"); held(PAD, b, 64, "?:4"); held(SAW, b, 62, "?:1 ?:1 ?:1 ?:1") if i >= 4 else None
        if i == 0: put_bar(D, b, crash(DR[n][0])); impact(b); ember(b, 0.3)
        if i % 4 == 3: pl_run(b, [10], steps=6)
        flag(b, 0.12)
    elif n == "A1":                                         # 8分のかき鳴らしで元気に
        strum(b, ST_8[i % 2], None if i < 8 else ST_C[i % 2]); bline(b, *BA[i % 2]); kl(b, "half")
        if i >= 8: held(PAD, b, 62, "?:4")
        if i % 4 == 3: flag(b, 0.25)
    elif n in ("B1", "B2"):                                 # ハーフタイムでためる。最後に夜明けの光がふくらむ
        strum(b, ST_SP[i % 2], None); SR.arp(b, ARP[i % 3], sh_open(b)); bline(b, *BB[i % 2]); kl(b, "half"); held(PAD, b, 64, "?:4")
        if i % 2 == 1: pl_run(b, [8], steps=6)
        if i == L - 2: DAWN.bar(b, "C4:8")
        if last: put_bar(D, b, dict(k="X.......X.......", s="........x.X.X.XX", h=NO, t="............3.4.", c="r...r..........."))
    elif n in ("サビ1", "サビ2", "大サビ"):                    # いちばん明るく強い。頭で一打、「食い止める」の所で一打。合間に声のかけら
        strum(b, ST_C[i % 2], ST_8[(i + 1) % 2]); bline(b, *BCH[i % 2]); kl(b, "half"); held(PAD, b, 66, "?:4")
        held(KR, b, 67, "R:0.5 ?:1, R:0.5 ?:2,"); held(SAW, b, 64, "?:1 ?:1 ?:1 ?:1")
        if i == 0: put_bar(D, b, crash(DR[n][0])); impact(b); ember(b, 0.35)
        if i == 11: impact(b); put_bar(D, b, {**DR[n][i], "t": "........1.2.3.4."})
        if i % 4 == 2: chop(b)
        if i % 8 == 7: pl_run(b, [10], steps=6)
        if i % 4 == 0 and i: ember(b, 0.15)
        if n == "大サビ" and last:
            SL.bar(b, "D---------------", sh_open(b)); SR.bar(b, "D---------------", TRI[0] or sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:4")
            put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c="c..............."))
    elif n == "間奏":                                       # 前半: リードとプラックのかけ合い。後半: ギターのかき鳴らしとフック
        bline(b, *BCH[i % 2]); kl(b, "half"); held(PAD, b, 64, "?:4")
        if i < 8:
            SR.arp(b, ARP[i % 3], sh_open(b))
            if i % 2 == 1: pl_run(b, [0, 8], steps=6)
        else: strum(b, ST_8[i % 2], ST_C[i % 2]); held(SAW, b, 62, "?:2 ?:2")
        if i == 8: put_bar(D, b, crash(DR[n][i])); impact(b)
        flag(b, 0.1)
    elif n == "ソロ":                                       # Kawaii のリードのソロ
        strum(b, ST_8[i % 2], ST_C[i % 2]); bline(b, *BCH[i % 2]); kl(b, "half"); held(PAD, b, 64, "?:4"); held(SAW, b, 62, "?:1 ?:1 ?:1 ?:1")
        if i == 0: put_bar(D, b, crash(DR[n][0]))
        if last: RIS.bar(b, "C4:4")
    elif n == "Cメロ":                                       # ドラムが抜けて、ピアノと声で思い出。後半でうしろの広がり
        held(KR, b, 62, "?:2, ?:1.5, ?:0.5,") if i % 2 == 0 else held(KR, b, 62, "R:0.5 ?:1.5, ?:2,"); kl(b, "long")
        held(PAD, b, 60, "?:4")                                    # v3: Cメロの途中で -3dB 下がった → きらめくパッドをはじめから敷き、ベースは3小節めから
        if i >= 2: BASS.bar(b, f"{N(bnote(b))}:4")
        if last: DAWN.bar(b, "C4:4")
    elif n == "落ちサビ":                                     # きらめくパッドとピアノだけ。後半にライドがうすく
        held(KR, b, 64, "?:2, ?:2,"); kl(b, "long"); held(PAD, b, 64, "?:4"); ember(b, 0.08)
        if i >= 4: BASS.bar(b, f"{N(bnote(b))}:4"); put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c="r...r...r...r..."))
    elif n == "ため":                                         # 大サビの前: 8分→16分で詰めて全員が戻る
        held(PAD, b, 64, "?:4"); kl(b, "half"); strum(b, ST_8[0], None); held(SAW, b, 62, "?:1 ?:1 ?:1 ?:1")
        BASS.bar(b, " ".join([f"{N(bnote(b))}:0.5"] * 8))
        put_bar(D, b, dict(k="X...X...X...X...", s=("....X.......X.X.", "X.X.X.X.XxXxXXXX")[i], h=NO, t=NO, c="r.r.r.r.r.r.r.r." if i == 0 else NO))
        if i == 0: RIS.bar(b, "D4:8")
    elif n == "後奏":                                         # 楽器が1つずつ抜けていく（ドラム → ベース → ギター）。最後は和音の壁と布のはためきだけ
        held(SAW, b, 62, "?:4"); held(PAD, b, 62, "?:4"); flag(b, 0.15 + 0.03 * i)
        if i < 2: put_bar(D, b, crash(DR[n][0]) if i == 0 else DR[n][i])
        if i < 4: bline(b, *BCH[i % 2])
        if i < 6: strum(b, ST_8[i % 2], None); kl(b, "half")
        if i == 0: impact(b); ember(b, 0.3)
if TECH:                                                        # テクニック版: 句の終わりの小節と間奏に、スライドで入りチョーキングで上げたまま止めるリードギター
    _lk = 0
    for b in range(S.nb):
        n, i, L, kd = S.scene_of(b)
        if (kd == "chorus" and i % 4 == 3 and i != L - 1) or (n == "間奏" and i % 2 == 1):
            LG.bar(b, NT.lick(S, b, SCL, _lk, voice, N)); _lk += 1
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.desc = ("仮: 眠れない辞書の曲調の NIKKE の曲の5曲め（にぎやかで笑い声の大きい人が、いちばん後ろに残る）。138・ハ短調・転調なし。バンドとピアノは辞書の音色、"
          "シンセは Kawaii future bass（声のようなリード・1拍ごとにふくらむスーパーソーの壁・プラック・きらめくパッド）。オリジナルの FX「赤い布のはためき」「燃える火の粒」"
          "「夜明けの光」「食い止める一打」「声のかけら」。ドラムだけで始まり、最後は楽器が1つずつ抜けて和音の壁と布のはためきだけが残る。自作")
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
FG = {"ドラム": 2.4, "前奏": 1.7, "A1": 2.3, "B1": 2.2, "サビ1": 1.8, "間奏": 2.0, "B2": 2.2, "サビ2": 1.9, "ソロ": 1.9, "Cメロ": 2.9, "落ちサビ": 2.6, "ため": 2.1, "大サビ": 2.0, "後奏": 2.2}
FG.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("FG", "").split(",") if "=" in x)})
final_gain(path, FG)
scene_gain(path, S, {"A1": 0.8, "サビ1": 1.2, "サビ2": 1.22, "落ちサビ": 0.95, "大サビ": 1.28}, only=lambda p: "主役" not in p["role"])   # v3: サビと A の差が +1.1dB → 広げる
scene_gain(path, S, {"ドラム": 1.6})
js = load(path)                                                                    # v3: 終わりの2小節で急に -2.2dB → 最後の2小節をゆっくり小さく（楽器が抜けたあとの和音の壁が消えていく）
for p_ in js["parts"]:
    g = list(p_.get("barGain", [1] * S.nb)) + [1] * S.nb
    for k, f in enumerate((0.8, 0.55)): g[S.nb - 2 + k] = round(g[S.nb - 2 + k] * f, 4)
    p_["barGain"] = g[:S.nb]
save(path, js)
js = load(path); drum_center(js); js["human"] = 0.35; js["guitarWobble"] = False; js["diGuitar"] = "emily"; js["swing"] = 0.0; js["swing16"] = 0.0
MIXDB = {"リードギター": -1.0, "指弾き": -4.5, "ピアノ": 0.5, "ギター": -1.5, "主役": 1.5, "Kawaii の和音": -1.0, "Kawaii のプラック": -0.5, "FX: Kawaii の声": 0.0, "FX: 赤い布": 2.0, "FX: 燃える": 0.0, "FX: 夜明け": 1.0, "FX: 食い止める": 0.0, "うしろ": -0.5, "上がっていく": -0.6}
if VOCAL:
    for _k in ("ギター", "ピアノ", "うしろ"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
save(path, js)
if VOCAL:                                                                          # 調声（この曲用）: クリアの声で、明るく大きく。人間らしさ（雪原の地図と同じ考え方）を入れる。サビは高い所で笑うようにのばし、Cメロは低く語る
    from vt3x_lib import backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony
    backing(path, 0.9)
    js = load(path); js["vocalLevel"] = round(float(js.get("vocalLevel", 0.6)) * 10 ** (-3 / 20), 4); save(path, js)   # v5: 台本の vocalLevel を -8dB にしても、ミックスダウンの測り（+15.2dB）は変わらなかった → -3dB に戻し、ミックスダウンで 10dB まで下げられるようにした。v3: ミックスダウンで歌が伴奏より +12.7dB（-3dB しか下げられない）→ 台本で -3dB
    # v4: 2026-12-14 人間「緋色のしんがり、もうちょい歌手っぽく歌って欲しいな」→ 歌手の歌い方に寄せる
    #   ・拍の頭の言葉は少し強く、裏の短い音は軽く（言葉のアクセント）。句の頭はしゃくって入る
    #   ・B は長い音をふくらませながらためる（クレッシェンド）。サビの長い音はビブラートを深く、遅めにかける（歌手ののばし方）
    #   ・句の終わりの長い音は、少し下げて離す（フォール）＋だんだん小さく（endDecay）
    #   ・サビは歌を2本、左右にうすく重ねて厚くする（vocalDouble。プロの歌の録り方）
    #   ・大きさの山を大きく（A は語る・B でためる・サビで張る）。人間らしさ（高さのゆれ・なめらかなつなぎ）も強める。音程の機械的な補正はさらに弱く
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        on = abs(x["pos"] % 1) < 1e-6; down = x["prev"] is not None and x["midi"] < x["prev"]
        if k == "verse":
            if x["head"]: mk += "/"
            elif on and x["pos"] % 2 < 1e-6 and L_ >= 0.5: mk += "!"
            elif L_ <= 0.5 and not on: mk += "?"
            if up and x["midi"] >= x["prev"] + 4 and "/" not in mk: mk += "/"
            if x["tail"] and L_ >= 1: mk += "\\"
        elif k == "pre":
            if x["head"]: mk += "/"
            if L_ >= 1: mk += "~"
            elif L_ <= 0.5 and not on: mk += "?"
        elif k == "chorus":
            if x["head"]: mk += "!/"
            elif up and x["midi"] >= x["prev"] + 4: mk += "/"
            elif on and x["pos"] % 2 < 1e-6: mk += "!"
            elif L_ <= 0.25: mk += "?"
            if L_ >= 1.5: mk += "~"
            if x["tail"] and L_ >= 1.5 and down: mk += "\\"
        elif k == "bridge":
            if L_ <= 0.6: mk += "?"
            if x["tail"] and L_ >= 1.3: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 10, "pre": 16, "chorus": 24, "bridge": 12, "outro": 12, "intro": 12, "solo": 10},
                 scoop=0.28, slash=0.6, vib_min_beats=1.0, vib_start=0.35, auto=0.3, breaths=0.0, head_fade=0.04,
                 humanPitch=0.7, legato=0.045, glide=1.3, vibratoRate=5.3, endDecay=3.0)
    base = {"verse": -0.08, "pre": 0.0, "chorus": 0.2, "bridge": -0.2}
    dyn = []; _hr = _rnd.Random(2158)
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base or n_ not in LYR: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.26 if k_ in ("pre", "bridge") else 0.08); w = _hr.uniform(-0.03, 0.03)
            dyn += [[st, base[k_] + lift - 0.1 + w], [st + 2, base[k_] + lift + 0.06 + w], [st + 4.5, base[k_] + lift + 0.12 + w], [st + 7.5, base[k_] + lift - 0.08 + w]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn
    js["vocalDouble"] = [{"from": b0 * S.beats, "to": (b0 + L_) * S.beats, "amount": 0.32} for n_, b0, L_, k_ in S.scenes if k_ == "chorus" and n_ in LYR]
    save(path, js)
    voice_by_scene(path, S, {}, default="clear")
    harmony(path, S, [("大サビ", 8, 15, Key("C", "minor", 4))], steps=2, vol=0.22)
    sing_ends(path, S, human=0.75)   # v7: 句の終わりの離し方を、人がそれぞれちがう長さで離すように
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and not p_.get("role", "").startswith("歌の役")]    # 主役①も正弦波（kfbSineLead）なので、歌の役（仮の声）だけを名前で消す
save(path, js)
