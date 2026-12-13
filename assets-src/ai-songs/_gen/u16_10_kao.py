# U16-10「午前零時の招待状」（仮）— 2026-12-12 人間「眠れない辞書みたいな曲を作りましょう。コンセプトは屋号Kao_Graphy、Kaoさん。NIKKEのコスプレをしてます。
#   今回はNIKKEシンデレラのコスプレです。曲作る前に1度歌詞を見せてください。」→「もうちょいNIKKEの要素と、コミケの要素。を入れて。」→「ガラスの馬車にして」→「おk」
#   曲を決める表を見せて「転調いらないかな。」→ イ長調ひとつで通す（A は F#m から入って暗め、サビは同じ調のまま明るく開く）。
# 眠れない辞書のシンプルさ（主役のシンセ・左右のクリーンギター・指弾きのベース・Naked Drums・目立たない鍵盤）を見本に、132 で書いた新しい曲。
# 物語: 冬のコミケの朝。ガラスの靴（鏡で盾）を持ち、銃をかかえて姫になる Kaoさん。十二時の鐘が鳴りおわるまでの舞踏会。
# この曲だけの音: ①十二時の鐘（前奏で3つ、走り出しで4つめ、大サビの前で5〜12）②ガラスの音（前奏のワルツ・間奏の問いかけ・最後の4音）③サビ頭の「撃ちぬく一打」（スネア＋フロアタム＋クラッシュ。銃の音は使わない）
# 形: 前奏（3拍子のワルツ。4拍子の中に4分の3連で書く＝1小節に2つの3拍子）→ 鐘の4つめで4拍子に走り出す → A → B → サビ1 → 間奏（ガラスの問いと主役の答え）
#   → B2 → サビ2 → ソロ → Cメロ（ワルツに戻る。音の種類を減らしていく）→ 落ちサビ → 鐘（5〜12つめ）→ 大サビ → 一打 → 足音が遠ざかる → ガラスの4音
# 主役: voiceLeadModern（2026-12-13 人間「シンセの音変えたいな…」→ 候補5つを聞いて「とりあえず5」。はじめは kfbOdinEdmLead）。歌の所では主役は鳴らさない。
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
VOCAL = _os.environ.get("VB_VOCAL") == "1"
FXP = _os.environ.get("FXPLUS") == "1"      # 2026-12-13 人間「もう少しFX入れてみたバージョンも欲しいかも」→ 空間（残響・広がり。エコーは使わない）と、場面の変わり目の FX を足した版

S = Song("99", "u16-10-kao", "午前零時の招待状（仮）", "An Invitation at Midnight", 132, 4, "A", "major", "歌もののポップロック（132・ワルツの前奏とCメロ・眠れない辞書の形を見本に）")
S.kit = "naked"; S.flags = "--bass finger " + S.flags + " --space room --space-wet 0.12"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.32

def T(u): return f"{u / 3:.10f}"                                # 3連の長さ（u＝3連8分の数。1小節＝12）
def W(s):                                                       # "C#6:2 A5:2 ..." を3連の長さに（数字＝3連8分の数）
    return " ".join(f"{x.split(':')[0]}:{T(float(x.split(':')[1]))}" for x in s.split())

HK = ["F#m7", "Dmaj7", "A/C#", "E", "F#m7", "Dmaj7", "Bm7", "C#7"]
AC = ["F#m", "F#m/E", "Dmaj7", "C#m7", "Bm7", "C#m7", "Dmaj7", "E7sus4", "F#m", "F#m/E", "Dmaj7", "A/C#", "Bm7", "E/G#", "A", "E7sus4"]
BC = ["Dmaj7", "E", "C#m7", "F#m7", "Bm7", "C#m7", "Dmaj7", "E7sus4"]
CHO = ["A", "C#m/G#", "F#m7", "Dmaj7", "Bm7", "E", "C#m7", "F#m7", "Dmaj7", "E/D", "C#m7", "F#m7", "Bm7", "Fmaj7", "E7sus4", "A"]
WZ = ["F#m", "Dmaj7", "Bm", "C#7", "F#m", "Dmaj7", "Bm7", "E7sus4"]
CH = {"前奏ワルツ": WZ, "走り出し": HK, "A1": AC, "B1": BC, "サビ1": CHO, "間奏": HK, "B2": BC, "サビ2": CHO, "ソロ": HK,
      "Cメロ": ["Dmaj7", "C#m7", "Bm7", "F#m7", "Dmaj7", "E/D", "C#m7", "E7sus4"], "落ちサビ": CHO[:8], "鐘": ["F#m7", "Dmaj7", "Bm7", "E"],
      "大サビ": CHO, "一打": ["A"], "足音1": ["A", "A"], "足音2": ["A", "A"], "足音3": ["A", "A"], "ガラス": ["A"], "余韻": ["A", "A"]}
KIND = {"前奏ワルツ": "intro", "走り出し": "solo", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "B2": "pre", "サビ2": "chorus",
        "ソロ": "solo", "Cメロ": "bridge", "落ちサビ": "bridge", "鐘": "pre", "大サビ": "chorus", "一打": "outro", "足音1": "outro", "足音2": "outro",
        "足音3": "outro", "ガラス": "outro", "余韻": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {9, 11, 1, 2, 4, 6, 8}
WALTZ = {"前奏ワルツ", "Cメロ"}

# ================= 旋律（歌の高さで書く）=================
M_A = ["R:0.5 C#4:0.5 E4:0.5 F#4:0.5 F#4:0.5 E4:0.5 F#4:0.5 A4:0.5", "G#4:0.5 A4:0.5 F#4:0.5 E4:0.5 C#4:1 R:1",
       "R:1 A4:0.5 A4:0.5 B4:0.5 C#5:0.5 B4:0.5 A4:0.5", "B4:0.75 A4:0.25 F#4:0.5 E4:0.5 F#4:1 R:1",
       "R:0.5 F#4:0.5 A4:0.5 D5:0.5 C#5:0.5 A4:0.5 B4:0.5 A4:0.5", "F#4:0.5 E4:0.5 F#4:0.5 G#4:0.5 A4:0.5 E4:0.5 R:1",
       "R:0.5 D5:0.5 C#5:0.5 B4:0.5 A4:0.5 F#4:0.5 A4:1", "B4:0.5 C#5:0.5 B4:0.5 G#4:0.5 E4:1.5 R:0.5",
       "R:0.5 C#5:0.5 C#5:0.5 B4:0.5 A4:0.5 F#4:0.5 E4:0.5 F#4:0.5", "A4:0.5 B4:0.5 G#4:0.5 F#4:0.5 C#4:1 R:1",
       "R:0.5 F#4:0.5 F#4:0.5 A4:0.5 C#5:0.5 E5:0.5 D5:0.5 C#5:0.5", "B4:0.5 C#5:0.5 E5:1 A4:1 R:1",
       "R:0.5 D5:0.5 D5:0.5 C#5:0.5 B4:0.5 A4:0.5 B4:0.5 D5:0.5", "C#5:0.5 B4:0.5 A4:0.5 G#4:0.5 E4:1 R:1",
       "R:1 F#4:0.5 G#4:0.5 A4:0.5 B4:0.5 C#5:0.5 D5:0.5", "E5:0.5 E5:2.5 R:1"]
M_B1 = ["D5:0.5 C#5:0.5 D5:0.5 E5:0.5 F#5:0.5 E5:0.5 D5:1", "C#5:0.5 B4:0.5 A4:0.5 C#5:0.5 E5:1 R:1",
        "E5:0.5 D5:0.5 E5:0.5 F#5:0.5 G#5:0.5 F#5:0.5 E5:1", "C#5:0.5 B4:0.5 C#5:0.5 E5:0.5 F#5:1 R:1",
        "F#5:0.5 F#5:0.5 E5:0.5 D5:0.5 E5:0.5 F#5:0.5 G#5:0.5 F#5:0.5", "F#5:0.5 E5:0.5 C#5:0.5 B4:0.5 C#5:0.5 E5:0.5 R:1",
        "R:1 C#5:0.5 E5:0.5 F#5:0.5 G#5:1.5", "G#5:0.5 F#5:0.5 E5:0.5 B4:0.5 R:2"]
M_B2 = ["D5:0.5 C#5:0.5 D5:0.5 E5:0.5 F#5:0.5 E5:1 R:0.5", "C#5:0.5 B4:0.5 A4:0.5 C#5:0.5 E5:1 R:1",
        "E5:0.5 D5:0.5 E5:0.5 F#5:0.5 G#5:0.5 F#5:0.5 E5:1", "C#5:0.5 B4:0.5 C#5:0.5 E5:0.5 F#5:1 R:1",
        "F#5:0.5 F#5:0.5 E5:0.5 D5:0.5 E5:0.5 F#5:0.5 G#5:1", "F#5:0.5 E5:0.5 C#5:0.5 B4:0.5 C#5:1 R:1",
        "R:2 E5:1 F#5:1", "G#5:0.5 F#5:0.5 E5:0.5 C#5:0.5 B4:0.5 E5:1.5"]
C1 = ["A4:0.5 E5:0.5 F#5:0.5 E5:1.5 R:1", "C#5:0.5 D5:0.5 C#5:0.5 A4:1.5 R:1",
      "B4:0.5 B4:0.5 C#5:0.5 D5:0.5 E5:0.5 F#5:0.5 E5:0.5 D5:0.5", "C#5:0.75 B4:0.25 A4:0.5 B4:0.5 C#5:1 R:1",
      "D5:0.5 D5:0.5 E5:0.5 F#5:0.5 A5:0.5 F#5:0.5 E5:0.5 D5:0.5", "E5:0.5 F#5:0.5 E5:0.5 C#5:0.5 B4:0.5 C#5:0.5 R:1",
      "R:0.5 A4:0.5 B4:0.5 C#5:0.5 E5:2", "D5:0.5 C#5:0.5 B4:0.5 A4:0.5 G#4:1 R:1",
      "A4:0.5 C#5:0.5 E5:0.5 A5:1 G#5:0.5 F#5:0.5 E5:0.5", "F#5:0.5 E5:0.5 D5:0.5 C#5:0.5 B4:0.5 C#5:0.5 R:1",
      "R:0.5 F#4:0.5 A4:0.5 C#5:0.5 F#5:0.5 E5:0.5 C#5:1", "B4:0.5 C#5:0.5 A4:0.5 F#4:0.5 E4:1 R:1",
      "D5:0.5 D5:0.5 D5:0.5 E5:0.5 F#5:0.5 E5:0.5 D5:0.5 B4:0.5", "C5:0.5 C5:0.5 A4:0.5 F4:0.5 A4:0.5 C5:0.5 R:1",
      "R:1 B4:0.5 A4:0.5 B4:2", "E5:0.5 C#5:0.5 B4:0.5 A4:2.5"]
C2 = list(C1)
C2[2] = "B4:0.5 C#5:0.5 D5:0.5 E5:0.5 F#5:0.5 E5:0.5 D5:1"
C2[4] = "D5:0.5 E5:0.5 F#5:0.5 A5:0.5 F#5:0.5 E5:0.5 D5:1"; C2[5] = "E5:0.5 F#5:0.5 E5:0.5 C#5:0.5 B4:1 R:1"
C2[6] = "R:0.5 A4:0.5 B4:0.5 C#5:0.5 E5:0.5 D5:1.5"; C2[7] = "C#5:1 B4:1 A4:1 R:1"
C2[9] = "F#5:0.5 E5:0.5 D5:0.5 C#5:0.5 D5:1 R:1"; C2[10] = "R:0.5 F#4:0.5 A4:0.5 C#5:0.5 F#5:0.5 E5:0.5 C#5:0.5 D5:0.5"
C2[12] = "D5:0.5 D5:0.5 E5:0.5 F#5:0.5 E5:0.5 D5:0.5 B4:1"
C2[14] = "R:0.5 B4:0.5 A4:0.5 B4:0.5 C#5:2"; C2[15] = "E5:0.5 F#5:0.5 A5:3"            # 終わりだけ高くのばす
CB = list(C1)
CB[8] = "A4:0.5 C#5:0.5 E5:0.5 A5:0.5 G#5:0.5 F#5:0.5 E5:0.5 F#5:0.5"; CB[9] = "E5:0.5 D5:0.5 C#5:0.5 B4:0.5 C#5:1 R:1"
CB[10] = C2[10]; CB[13] = "C5:0.5 C5:0.5 A4:0.5 C5:1 R:1.5"; CB[14] = "B4:1 A4:0.5 B4:1.5 R:1"; CB[15] = "C#5:0.5 E5:0.5 B4:1 A4:2"
M_CM = [W("C#5:2 D5:2 E5:2 F#5:4 E5:1 D5:1"), W("C#5:2 B4:1 A4:1 B4:2 C#5:4 R:2"),                       # Cメロ: ワルツの中で大きく弧
        W("D5:2 E5:2 F#5:2 A5:2 G#5:1 F#5:1 E5:2"), W("F#5:2 E5:1 D5:1 C#5:2 B4:4 R:2"),
        W("B4:1 C#5:1 D5:2 E5:2 F#5:2 E5:2 D5:1 C#5:1"), W("B4:2 A4:1 G#4:1 A4:2 B4:4 R:2"),
        W("C#5:2 E5:2 G#5:2 R:6"), W("F#5:2 E5:1 D5:1 E5:2 B4:2 E5:4")]
M_OC = ["R:1 C#5:0.5 B4:0.5 A4:0.5 A4:1.5", "B4:0.5 C#5:0.5 B4:0.5 G#4:0.5 E4:1 R:1",
        "R:0.5 A4:0.5 A4:0.5 B4:0.5 C#5:0.5 E5:0.5 C#5:0.5 B4:0.5", "A4:0.5 F#4:0.5 A4:0.5 B4:0.5 A4:1 R:1",
        "R:0.5 F#4:0.5 A4:0.5 D5:0.5 C#5:0.5 B4:0.5 A4:0.5 B4:0.5", "C#5:0.5 C#5:0.5 B4:0.5 A4:0.5 G#4:1 R:1",
        "E4:0.5 G#4:0.5 B4:0.5 C#5:0.5 B4:1 R:1", "A4:0.5 B4:0.5 A4:0.5 F#4:2.5"]
HOOK = ["F#5:0.5 R:0.25 F#5:0.25 E5:0.5 C#5:0.5 R:0.5 A5:1.5", "G#5:0.5 F#5:0.5 E5:0.5 C#5:0.5 E5:2",
        "F#5:0.5 R:0.25 F#5:0.25 E5:0.5 C#5:0.5 R:0.5 B5:1.5", "A5:0.5 G#5:0.5 E5:1 F#5:2",
        "F#5:0.5 R:0.25 F#5:0.25 E5:0.5 C#5:0.5 R:0.5 A5:1.5", "G#5:0.5 F#5:0.5 E5:0.5 D5:0.5 E5:0.5 F#5:1.5",
        "D5:0.5 E5:0.5 F#5:0.5 A5:0.5 C#6:1 B5:1", "C#6:1 B5:0.5 G#5:0.5 F5:1 R:1"]
SOLO = [HOOK[0], "G#5:0.25 A5:0.25 G#5:0.5 F#5:0.5 E5:0.5 C#5:1 R:1", "R:0.5 C#5:0.5 E5:0.5 A5:0.5 G#5:1 E5:1", "F#5:3 R:1",
        HOOK[4], HOOK[5], "D5:0.25 E5:0.25 F#5:0.25 A5:0.25 B5:0.5 A5:0.5 F#5:1 E5:1", "F5:1 G#5:1 B5:1 C#6:1"]
ASK = ["C#6:0.5 A5:0.5 F#5:0.5 R:2.5", "R:4", "D6:0.5 A5:0.5 F#5:0.5 R:2.5", "R:4"]          # 間奏: ガラスの問いかけ
ANS = ["R:4", "R:1 E5:0.5 F#5:0.5 A5:1.5 R:0.5", "R:4", "R:1 C#5:0.5 E5:0.5 G#5:1.5 R:0.5"]   # 主役の答え
WZM = [W("C#6:2 A5:2 F#5:2 A5:3 G#5:1 F#5:2"), W("F#5:2 E5:2 D5:2 F#5:4 R:2"), W("B5:2 F#5:2 D5:2 F#5:3 E5:1 D5:2"),
       W("C#5:2 F5:2 G#5:2 B5:4 R:2"), W("C#6:2 A5:2 F#5:2 C#6:3 B5:1 A5:2"), W("A5:2 F#5:2 D5:2 C#5:4 R:2"),
       W("D5:2 F#5:2 B5:2 A5:2 F#5:2 D5:2"), W("E5:2 A5:2 B5:2 B5:6")]
def gal(l, k):                                                 # 旋律のリズムを小節ごとに変える（楓のしおりと 59% → 2026-12-12）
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
M_A = GV(M_A, 3); M_B1 = GV(M_B1, 0); C1 = GV(C1, 1); C2 = GV(C2, 2); CB = GV(CB, 1); M_OC = GV(M_OC, 0)
MEL = {"前奏ワルツ": ["R:4"] * 8, "走り出し": HOOK, "A1": M_A, "B1": M_B1, "サビ1": C1, "間奏": ["R:4"] * 8, "B2": M_B2, "サビ2": C2, "ソロ": SOLO,
       "Cメロ": M_CM, "落ちサビ": M_OC, "鐘": ["R:4"] * 4, "大サビ": CB, "一打": ["R:4"], "足音1": ["R:4"] * 2, "足音2": ["R:4"] * 2, "足音3": ["R:4"] * 2, "ガラス": ["R:4"], "余韻": ["R:4"] * 2}
for _k, _v in MEL.items():
    assert len(_v) == len(CH[_k]), (_k, len(_v))
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1]) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)
for _l in WZM + ASK + ANS: assert abs(sum(float(x.split(":")[1]) for x in _l.split()) - 4) < 1e-6, _l

# 歌詞（1小節の音の数＝かなの数。「っ」「ー」なし・曲名の言葉（れいじ・しょうたいじょう）なし）
CH1 = ["うちぬけ", "かおさん", "じゅうにじのかねが", "なるまえに", "ひとりでたたかう", "おひめさまの", "すがたを", "まとうひも"]
LYR = {"A1": ["しはつのまどに", "しろいいき", "ありあけへと", "むかうあさ", "かがみのくつを", "かばんにつめ", "ながいかみを", "ゆいあげる",
              "ふゆのかいじょう", "ながいれつ", "ひとなみのなか", "かおさん", "みがいたじゅうを", "かかえたら", "きみはひめに", "なる"],
       "B1": ["きれいなものが", "すきなのは", "じぶんをすきで", "いたいから", "よごれたなまえを", "ぬぐうように", "かがみを", "みつめて"],
       "サビ1": CH1 + ["おとしたくつは", "ひろわないで", "むかえなんて", "またないで", "せかいでいちばん", "きれいなのは", "いまの", "きみだよ"],
       "B2": ["かこみのわが", "ほどけたら", "こんどはきみが", "とるばんだ", "しまのつくえの", "しんかんも", "もう", "のこりわずか"],
       "サビ2": ["うちぬけ", "かおさん", "がらすのばしゃは", "おいてきた", "あるいていける", "きょりだから", "このあしで", "いくの",
               "がらすのくつを", "たてにして", "つめたいかぜも", "はねかえし", "ふゆのありあけ", "いちばんぼし", "こんやも", "ひかれ"],
       "Cメロ": ["だれになにを", "いわれても", "しんじたものは", "うつくしい", "きずついたままの", "よろいでも", "きみは", "かがやいてる"],
       "落ちサビ": ["かおさん", "ありがとう", "ひかりのなかの", "よこがおに", "みとれたままで", "じゅうにじが", "すぎてゆく", "しずかに"],
       "大サビ": CH1 + ["かたづけのあとの", "ゆうやけに", "またねのこえが", "しろくなる", "がらすのくつより", "たしかな", "きみの", "あしおと"]}
if _os.environ.get("KIMI") == "1":                                # 2026-12-13 人間「歌詞のKaoさんを君に変えたバージョンもください。」→ 音の数（かなの数）はそのままに言いかえる
    LYR["A1"][11] = "きみだけ"                                     # 人波の中　Kaoさん → 人波の中　君だけ
    for _k in ("サビ1", "サビ2", "大サビ"): LYR[_k][1] = "きみなら"   # 撃ちぬけ　Kaoさん → 撃ちぬけ　君なら
    LYR["落ちサビ"][0] = "ねえきみ"                                  # Kaoさん　ありがとう → ねえ君　ありがとう
assert _os.environ.get("KIMI") == "1" or "かおさん" in LYR["A1"]
BAD = [(_k, _j, _w, len(morae(_w)), sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))) for _k, _v in LYR.items() for _j, _w in enumerate(_v)
       if len(morae(_w)) != sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))]
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
assert not any(("れいじ" in w or "しょうたい" in w) for v in LYR.values() for w in v)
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
LEAD = S.track("主役（ボーカル風のリード）", "lead", patch="voiceLeadModern", volume=0.11, pan=0.0, reverb=0.26,
               # v6（2026-12-13 人間「シンセちょっと透き通る用な音に調整しよう」）: こもる低い中域（250Hz より下・750Hz あたりの鼻にかかる所）を削って芯を細くし、
               #   とがる 3〜5kHz は前のまま抑えつつ、上の空気（〜5.6kHz）を少し通す。残響は長く明るめに、左右に少し広げる
               fx=[{"type": "filter", "kind": "highpass", "freq": 300, "q": 0.6}, {"type": "eq", "low": -4, "mid": -3.5, "midHz": 750, "high": -3},
                   {"type": "filter", "kind": "lowpass", "freq": 5600, "q": 0.5},
                   {"type": "plate", "mix": 0.3, "size": 1.9, "tone": 0.05}, {"type": "widen", "mix": 0.38}] + ([{"type": "reverb", "mix": 0.18}] if FXP else []))
GLASS = S.track("ガラスの音", "keys", patch="glassPluck", volume=0.07, pan=0.08, reverb=0.34,
                fx=[{"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.5}, {"type": "eq", "low": 0, "mid": 0, "midHz": 2000, "high": -3},
                    {"type": "plate", "mix": 0.3, "size": 1.8, "tone": -0.2}] + ([{"type": "reverb", "mix": 0.22}, {"type": "widen", "mix": 0.35}] if FXP else []))
BELL = S.track("十二時の鐘", "keys", patch="surgeBell1", volume=0.06, pan=-0.06, reverb=0.45,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 3600, "q": 0.5}, {"type": "plate", "mix": 0.36, "size": 2.4, "tone": -0.3}] + ([{"type": "reverb", "mix": 0.3}] if FXP else []))
KSP = [{"type": "reverb", "mix": 0.14}] if FXP else []
KL = S.track("鍵盤（左手）", "keys", patch="surgeKeysLightEp", volume=0.05, pan=-0.05, reverb=0.22, fx=KSP)
KR = [S.track(f"鍵盤（右手）{i + 1}", "keys", patch="surgeKeysLightEp", volume=0.04, pan=0.1, reverb=0.24, fx=KSP) for i in range(3)]
PAD = [S.track(f"うしろの広がり{i + 1}", "pad", patch="surgePadCrystals", volume=0.01, pan=(-0.3, 0.3, 0.0)[i] * (1.8 if FXP else 1), reverb=0.55 if FXP else 0.42,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 4200, "q": 0.6}] + ([{"type": "reverb", "mix": 0.3}, {"type": "widen", "mix": 0.4}] if FXP else [])) for i in range(3)]
BASS = S.track("指弾きのベース", "bass", **{**rock_bass_spec(0.2), "ampDrive": 0.08})
CSP = lambda v, pn, sus: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "reverb": 0.2, "humanPitch": 0, "sustain": sus, "release": 0.4,
                          "fx": [{"type": "filter", "kind": "highpass", "freq": 130, "q": 0.7}] + ([{"type": "reverb", "mix": 0.1}] if FXP else [])}
GL = [S.track(f"Lギター（クリーンのかき鳴らし）{i + 1}弦め", "guitar", **CSP(0.06, -0.6, 1.0)) for i in range(6)]
GR = [S.track(f"Rギター（クリーン）{i + 1}弦め", "guitar", **CSP(0.056, 0.6, 2.0)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 2101), G2.Strummer(GR, S, 2102)
if FXP:
    REV = S.track("FX: 逆回しのふくらみ", "guitar", patch="kfbReverseSwell", volume=0.03, pan=0, reverb=0.3, modulate=False)
    # （v5: シンバルの逆回しときらめくパッドを足すと、パート別の書き出しの 15 チャンネルをこえた → 逆回しのふくらみだけにして、広がりは今のパッドで）
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.024, pan=0, reverb=0.3)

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
def strum(b, pl, pr, fe=8):
    c = simple(S.chords[b]); TRI[0] = G2.triad(c, TRI[0], top_lo=64, top_hi=75, groups=((2, 3, 4), (3, 4, 5)))
    SL.bar(b, pl, sh_open(b), feel=fe); SR.bar(b, pr, TRI[0], feel=fe)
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
    KL.bar(b, {"long": f"{N(r)}:4", "half": f"{N(r)}:2 {N(f)}:2", "push": f"{N(r)}:1.5 {N(f)}:1 {N(r + 12)}:1.5"}[kind])
def waltz_keys(b, right=True):                                   # ワルツ: 左手は小節の頭（ブン）、右手は2・3拍め（チャッ・チャッ）。1小節に2つ
    r = bnote(b, 45); q = T(2)
    KL.bar(b, f"{N(r)}:{T(6)} {N(r + 7)}:{T(6)}")
    if right: held(KR, b, 66, f"R:{q} ?:{q}, ?:{q}, R:{q} ?:{q}, ?:{q},")
def waltz_bass(b): r = bnote(b); BASS.bar(b, f"{N(r)}:{T(4)} R:{T(2)} {N(r + 7)}:{T(4)} R:{T(2)}")
def waltz_drums(b, ride=True):                                   # 1拍めにフロアタムをやわらかく、2・3拍めにライド
    q = T(2); D.tom(b, f"D3:{q} R:{T(4)} D3:{q} R:{T(4)}")
    if ride: D.R.bar(b, f"R:{q} D2:{q} D2:{q} R:{q} D2:{q} D2:{q}")
def bell(b, s="A3:4"): BELL.bar(b, s)

ST_A = ("D-------D-u-----", "D-----u---u-D---")                 # A: すき間の多いかき鳴らし
ST_B = ("D-u-D-u-D-u-D-u-", "D-u-D-u-D-u-D---")                 # B: 8分のかき鳴らし（見本の1つめ）
ST_C = ("D---D--uD--uD-Du", "D-D-D--u-uD-D--u", "D---D--uD--uD--u", "D-D---DuD-D---Du")   # サビ: 16分で振る（間をあけて）
BA = (("x-------x--x----", "0 0 4"), ("x-----x---x-x---", "0 4 2 0"))
BB = (("x-x-x-x-x-x-x-x-", "0 0 0 0 2 2 4 4"), ("x-x-x-x-x-x-x-xx", "0 0 0 0 4 4 2 1 0"))
BCH = (("x--x--x-x--x--x-", "0 0 4 0 7 4"), ("x--x--x-x-x-x-x-", "0 0 4 2 0 4 2 a"),
       ("x--x--x-x--x-x--", "0 7 4 0 0 2 4"), ("x--x--x---x-x-x-", "0 0 4 7 4 2 a"))
LIB = Library(seed=2101); TR = _rnd.Random(2101)
RUN = [dict(k="X.....X.X.....X.", s="....X.......X...", h="X.x.x.x.X.x.x.x."), dict(k="X.....X.X...X...", s="....X.......X..o", h="X.x.x.x.X.x.x.xO")]
GA_ = [dict(k="X.......X.x.....", s=NO, h="x.x.x.x.x.x.x.x."), dict(k="X.......X.x...x.", s=NO, h="x.x.x.x.x.x.x.xo")]
GA = [dict(k="X.......X.x.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="X.....X...x.....", s="........X......o", h="x.x.x.x.x.x.xox.")]
GB = [dict(k="X...X...X...X...", s="....X.......X...", h=NO, t="4.4.4.4.4.4.4.4."), dict(k="X...X...X...X.X.", s="....X.......X.X.", h=NO, t="4.4.4.4.4.4.4...")]
G1 = [dict(k="X..X..X...X..X..", s="....X.......X...", h="x.x.x.x.x.x.x.xO"), dict(k="X..X..X...X.....", s="....X.......X..o", h="x.x.x.x.x.x.xOx.")]
G2_ = [dict(k="X..X..X...X..X..", s="....X.......X...", h=NO, c="r.r.r.r.r.r.r.r."), dict(k="X..X..X...X.....", s="....X.......X..o", h=NO, c="r.r.r.r.r.r.r.u.")]
GBIG = [dict(k="X..X..X...X..X..", s="....X.......X...", h="x.x.x.x.x.x.x.xO", c="u...u...u...u..."), dict(k="X..X..X...X.....", s="....X.......X..o", h="x.x.x.x.x.x.xOx.", c="u...u...u...u...")]
GINT = [dict(k="X.........X.....", s="........X.......", h="x...x...x...x..."), dict(k="X.........X..x..", s="........X.......", h="x...x...x.......", t="............4.44")]
LIN4 = ["S4K4", "1K4K", "S1S4", "44S4"]; LIN8 = ["S1S2K4K4", "SS11K44K", "S1K2S4K4", "1K2K3K4N"]
def put_lin(bar, seq):
    st = 16 - len(seq); L = {k: list(bar[k]) for k in "kshtc"}
    for j, ch in enumerate(seq):
        p = st + j
        for k in "kshtc": L[k][p] = "."
        if ch == "S": L["s"][p] = "X" if j == 0 else "x"
        elif ch == "K": L["k"][p] = "x"
        elif ch == "N": L["c"][p] = "c"; L["k"][p] = "X"
        else: L["t"][p] = ch
    for k in "kshtc": bar[k] = "".join(L[k])
def drum(b, pats, fill=None, crash_=False, i=0, shot=False):
    g = pats[i % len(pats)]; bar = {"k": g["k"], "s": g["s"], "h": g["h"], "t": g.get("t", NO), "c": g.get("c", NO)}
    if fill == "lin4": put_lin(bar, TR.choice(LIN4))
    elif fill == "lin8": put_lin(bar, TR.choice(LIN8))
    elif fill == "gmd":
        f = LIB.gmd_fill_bar(bpm=132, energy=(0.5, 0.95))
        if f: bar.update({k: f[k] for k in "kshtc"})
        else: put_lin(bar, TR.choice(LIN8))
    if crash_: bar["c"] = "C" + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]
    if shot:                                                     # 撃ちぬく一打: スネア＋フロアタム＋キック＋クラッシュを同時に、そのあと半拍あける
        bar["s"] = "X" + bar["s"][1:]; bar["t"] = "4" + bar["t"][1:]; bar["k"] = "X" + bar["k"][1:]; bar["c"] = "C" + bar["c"][1:]
        for k in "kshtc": bar[k] = bar[k][0] + "." + bar[k][2:]
        bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)
def fill_at(i, L):
    if i == L - 1: return TR.choice(("gmd", "lin8"))
    return "lin4" if i % 4 == 3 else None

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if VOCAL and n in LYR:                                 # 歌う所: 主役のシンセは鳴らさない（歌をなぞるリードはなし）
        V.bar(b, ln); LY.bar(b, ln, LYR[n][i])
    elif ln != "R:4":
        LEAD.bar(b, phrase(ln, MODE[kd]))
    if n == "前奏ワルツ":                                   # 鏡の前: ガラスの音のワルツ → 鍵盤 → ベース。鐘は 4・5・6 小節め（1〜3つめ）
        GLASS.bar(b, WZM[i])
        if i >= 2: waltz_keys(b, right=i >= 4)
        if i >= 4: waltz_bass(b); held(PAD, b, 64, "?:4")
        if i in (3, 4, 5): bell(b)
        if last: RIS.bar(b, "C4:4"); D.R.bar(b, f"R:{T(6)} D2:{T(2)} D2:{T(2)} D2:{T(2)}")
    elif n == "走り出し":                                    # 鐘の4つめで4拍子へ。全員で走り出す（主役の呼びかけ）
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4], fe=16); bline(b, *BCH[i % 4]); drum(b, RUN, fill=fill_at(i, L), crash_=i == 4, i=i, shot=i == 0)
        held(KR, b, 67, "R:0.5 ?:1, R:0.5 ?:2,"); kl(b, "push"); held(PAD, b, 64, "?:4")
        if i == 0: bell(b, "A3:8")
    elif n == "A1":                                         # 会場の列: はじめはキックとハイハットとギター1本。後半で鍵盤とRギター
        if i < 8:
            SL.bar(b, ST_A[i % 2], sh_open(b)); bline(b, *BA[i % 2]); drum(b, GA_ if i < 4 else GA, fill="lin4" if i == 7 else None, i=i)
            if i >= 4: kl(b, "long")
        else:
            SL.bar(b, ST_A[i % 2], lo_of(b)); SR.arp(b, ("0-3-1-4-2---3-1-", "1-4-2---0-3-4-2-")[i % 2], sh_open(b)); bline(b, *BA[i % 2])
            drum(b, GA, fill=fill_at(i, L) if i % 4 == 3 else None, crash_=i == 8, i=i); kl(b, "half"); held(KR, b, 64, "R:1 ?:1, R:1 ?:1,")
    elif n in ("B1", "B2"):                                 # B: フロアタムで上がっていく。8分のかき鳴らし
        strum(b, ST_B[i % 2], ST_B[(i + 1) % 2]); drum(b, GB, fill=fill_at(i, L), crash_=i == 0, i=i); bline(b, *BB[i % 2])
        kl(b, "half"); held(KR, b, 64 + i // 3, "?:2, ?:2,"); held(PAD, b, 62, "?:4")
        if i == L - 2: RIS.bar(b, "D4:8")
        if n == "B2" and i < 4:                             # 囲み撮影: はずむ（ギターの左右の会話）
            SL.bar(b, "D---D-u-........", sh_open(b)); SR.bar(b, "........D-u-D-u-", TRI[0] or sh_open(b))
        if n == "B1" and last:                              # 「みつめて」のあと3拍めで全員止まる（一拍とめる）
            SL.bar(b, "D---D-u-........", sh_open(b)); SR.bar(b, "D---D-u-........", TRI[0] or sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:1.5 R:2.5")
            put_bar(D, b, dict(k="X.......X.......", s="....X...........", h=NO, t=NO, c="r.r.r..........."))
    elif n in ("サビ1", "サビ2", "大サビ"):
        pats = {"サビ1": G1, "サビ2": G2_, "大サビ": GBIG}[n]
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4], fe=16); bline(b, *BCH[i % 4])
        drum(b, pats, fill=fill_at(i, L) if not (n == "大サビ" and last) else None, crash_=i in (4, 8, 12), i=i, shot=i == 0)
        kl(b, "push"); held(KR, b, 67, "R:0.5 ?:1, R:0.5 ?:2,"); held(PAD, b, 64, "?:4")
        if n != "サビ1" and i % 4 == 0: GLASS.bar(b, "R:3 C#6:0.5 A5:0.5")      # サビ2・大サビ: ガラスの音をひとつ足す
        if n == "大サビ" and last:                           # 「あしおと」: 全員でのばして、次の一打へ
            SL.bar(b, "D---------------", sh_open(b)); SR.bar(b, "D---------------", sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:4")
            put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c="C..............."))
    elif n == "間奏":                                        # ガラスの問いかけ → 主役の答え
        strum(b, ST_A[i % 2], ST_A[(i + 1) % 2]); bline(b, *BA[i % 2]); drum(b, GINT, fill="lin8" if last else None, crash_=i == 0, i=i)
        kl(b, "half"); held(PAD, b, 64, "?:4")
        if ASK[i % 4] != "R:4": GLASS.bar(b, ASK[i % 4])
        if ANS[i % 4] != "R:4": LEAD.bar(b, phrase(ANS[i % 4], "fan"))
    elif n == "ソロ":                                        # 主役のソロ
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4], fe=16); bline(b, *BCH[i % 4]); drum(b, G1, fill=fill_at(i, L), crash_=i in (0, 4), i=i)
        kl(b, "push"); held(PAD, b, 64, "?:4")
    elif n == "Cメロ":                                       # ワルツに戻る。音の種類を減らしていく（タム＋ライド → ライドなし → 鍵盤とガラスだけ）
        waltz_keys(b, right=True)
        if i < 6: waltz_bass(b)
        if i < 4: waltz_drums(b, ride=True); held(PAD, b, 64, "?:4")
        elif i < 6: waltz_drums(b, ride=False)
        if i >= 4: GLASS.bar(b, W("R:6 C#6:2 B5:2 A5:2") if i % 2 == 0 else W("R:12"))
        if last: RIS.bar(b, "C4:4")
    elif n == "落ちサビ":                                     # 歌と鍵盤とガラスだけ
        held(KR, b, 64, "?:2, ?:2,"); kl(b, "long")
        if i % 2 == 1: GLASS.bar(b, "R:2 E6:0.5 C#6:0.5 A5:1")
        if last: put_bar(D, b, dict(k=NO, s="........o.o.oOOO", h=NO, t=NO, c=NO))
    elif n == "鐘":                                          # 鐘の5〜12つめ（1小節に2つ）。だんだん全員が戻る
        bell(b, "A3:2 A3:2"); held(PAD, b, 64, "?:4"); kl(b, "half")
        BASS.bar(b, " ".join([f"{N(bnote(b))}:0.5"] * 8) if i >= 2 else f"{N(bnote(b))}:4")
        put_bar(D, b, dict(k="X...X...X...X..." if i < 2 else "X.X.X.X.X.X.X.X.", s=("........X.......", "....X.......X...", "....X...X...X...", "X.X.X.X.XxXxXXXX")[i],
                           h=NO, t=NO, c="r.r.r.r.r.r.r.r." if i == 1 else NO))
        if i >= 2: strum(b, ST_B[0], ST_B[1])
        if i == 0: RIS.bar(b, "D4:16")
    elif n == "一打":                                        # 全員で1打（のばして余韻）
        SL.bar(b, "D---------------", sh_open(b)); SR.bar(b, "D---------------", sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:3 R:1")
        held(PAD, b, 64, "?:8"); held(KR, b, 64, "?:6"); KL.bar(b, f"{N(bnote(b, 45))}:6")
        put_bar(D, b, dict(k="X...............", s="X...............", h=NO, t="4...............", c="C..............."))
    elif n.startswith("足音"):                               # 足音が遠ざかる（スネアのゴーストを4分で）
        put_bar(D, b, dict(k=NO, s="o...o...o...o...", h=NO, t=NO, c=NO))
        if n == "足音1" and i == 0: held(PAD, b, 64, "?:4")
    elif n == "ガラス":                                       # 前奏のワルツの最初の4音
        GLASS.bar(b, W("C#6:2 A5:2 F#5:2 A5:6"))
if FXP:                                                         # 場面の変わり目の FX と、静かな場面の空間
    nxt = {"前奏ワルツ", "B1", "B2", "ソロ", "鐘", "落ちサビ"}        # この場面の最後の小節で、次の場面へ吸いこむ
    for b in range(S.nb):
        n, i, L, kd = S.scene_of(b)
        if i == L - 1 and n in nxt:
            REV.bar(b, "R:2 C4:2")
        if (n == "前奏ワルツ" and i >= 2) or n in ("Cメロ", "落ちサビ") or (n in ("サビ2", "大サビ") and i % 2 == 0) or n == "一打":
            if n in ("Cメロ", "落ちサビ") or (n == "前奏ワルツ" and i < 4): held(PAD, b, 67, "?:4")
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.desc = ("仮: 眠れない辞書のシンプルさを見本に、132 で書いた歌もののポップロック。イ長調（転調なし。A は F#m から）。コンセプト「冬のコミケの Kaoさん（ガラスの靴の姫のコスプレ）」。"
          "この曲だけの音「十二時の鐘」「ガラスの音」「サビ頭の撃ちぬく一打」。前奏とCメロはワルツ（4分の3連で、1小節に2つの3拍子）。"
          "鐘は前奏で3つ、走り出しで4つめ、大サビの前に5〜12つめ。サビの終わりは ♭Ⅵ（Fmaj7）の色。最後は足音が遠ざかり、ガラスの4音で終わる。自作")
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
FG = {"前奏ワルツ": 2.6, "走り出し": 1.8, "A1": 2.6, "B1": 1.7, "サビ1": 1.8, "間奏": 2.0, "B2": 1.7, "サビ2": 1.9, "ソロ": 1.7, "Cメロ": 2.4,
      "落ちサビ": 2.4, "鐘": 2.0, "大サビ": 2.1, "一打": 2.0, "足音1": 2.6, "足音2": 2.6, "足音3": 2.6, "ガラス": 2.8, "余韻": 2.8}
FG.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("FG", "").split(",") if "=" in x)})
final_gain(path, FG)
scene_gain(path, S, {"A1": 0.85, "サビ1": 1.1, "サビ2": 1.13, "Cメロ": 0.9, "落ちサビ": 0.85, "大サビ": 1.22}, only=lambda p: "主役" not in p["role"])
scene_gain(path, S, {"前奏ワルツ": 1.4})                         # v2: 前奏を仕上げで上げると走り出しで鳴っている音が急に下がった → パートの音量で上げる
scene_gain(path, S, {"足音1": 0.8, "足音2": 0.5, "足音3": 0.28}, only=lambda p: p["role"] == "スネア")
js = load(path); drum_center(js); js["human"] = 0.35; js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.1
# ミックスダウン（v1 のステムで測った）: 主役 -26.5・ガラス -32.5・鐘 -39.1dB で、この曲だけの音が埋もれる → 主役 +2・ガラス +3・鐘 +5
MIXDB = {"指弾き": -5.0, "鍵盤": 3.6, "ギター": 2.2, "主役": 8.4, "ガラス": 7.0, "鐘": 9.0, "FX: 逆回し": 1.0, "うしろの広がり": -1.3, "上がっていく": -0.4}
if VOCAL:
    for _k in ("ギター", "鍵盤", "うしろの広がり"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
save(path, js)
if VOCAL:                                                                          # 調声（この曲用）: クリアの声で、凛として、Cメロと落ちサビはささやくように近く
    from vt3x_lib import backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        if k == "verse":                                     # A: 語るように。裏の短い音は弱く、句のおしまいは下ろす
            if x["pos"] % 1 and L_ <= 0.5: mk += "?"
            if x["tail"] and L_ >= 1: mk += "\\"
        elif k == "pre":                                     # B: 上へ上へ。跳ぶ所をしゃくる
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 3: mk += "/"
        elif k == "chorus":                                  # サビ: 「うちぬけ」の頭を強く。跳び上がりをしゃくる。のばしはゆらす
            if x["head"]: mk += "!"
            elif up and x["midi"] >= x["prev"] + 5: mk += "/"
            elif L_ <= 0.5 and x["pos"] % 1: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
        elif k == "bridge":                                  # Cメロ・落ちサビ: 静かに。短い音は弱く、のばしだけゆらす
            if L_ <= 0.6: mk += "?"
            if x["tail"] and L_ >= 1.3: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 7, "pre": 10, "chorus": 15, "bridge": 11, "outro": 10, "intro": 10, "solo": 8},
                 scoop=0.1, slash=0.3, vib_min_beats=1.5, vib_start=0.45, auto=0.55, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.12, "pre": 0.02, "chorus": 0.12, "bridge": -0.2}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base or n_ not in LYR: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.2 if k_ in ("pre", "bridge") else 0.06)
            dyn += [[st, base[k_] + lift - 0.06], [st + 3, base[k_] + lift + 0.06], [st + 7.5, base[k_] + lift]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="clear")
    harmony(path, S, [("大サビ", 8, 15, Key("A", "major", 4))], steps=2, vol=0.24)
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
