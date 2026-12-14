# U16-11「赤い灯の在りか」（仮）— 2026-12-13 人間「眠らない辞書をに似た曲を、NIKKEバージョンで作りましょう。FXもたして味を出してもらいたいのと、場合によってはオリジナルのFXを作るようにしてください。
#   また、シンセ系の音は音色の調整もしてください。各キャラクター事に作りましょう。」→ 1曲め（冷静な部隊のリーダー。胸の奥に、赤く燃える「もうひとり」がいる）。
#   歌詞は名前・ゲームの言葉を入れずに言いかえる（人間が選んだ）。歌詞を見せて「次」、曲を決める表を見せて「良い」。
# 148・ホ短調（転調なし）。声はクール1種類。Aメロはハーフタイム、サビで走る。
# この曲だけの音（オリジナルの FX）: ①無線のざらつき（ノイズ fxRiser A4 を電話の帯域 1〜2.6kHz だけ通す）②もうひとつの鼓動（808 の低い「ドクン」を2つ重ね、2つめだけ 16分遅らせて少し明るく）
#   ③逆回しの赤い残響（kfbReverseSwell で場面の変わり目を吸いこむ）。空間は残響と広がりだけ（エコーは使わない）。
# 主役: modernLead を冷たく芯のある音に調整（220Hz より下を削る・上限 5.2kHz・残響は短め・左右に少しだけ広げる）。表では kfbSquareLead だったが点数が低く、くらべて変えた。
# 始まり: 無線と鼓動ひとつ → 鼓動がふたつ → 三人がそろって走り出す。終わり: 全員の1打のあと、2つめの鼓動だけが2つ鳴って止まる。
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
import nikke_tone as NT     # v8: 2026-12-14 人間「音色が同じようにキャラクター曲は作って欲しいな」→ 眠れない辞書の音色にそろえる
VOCAL = _os.environ.get("VB_VOCAL") == "1"
SPACE = _os.environ.get("SPACE") == "1"    # 2026-12-13 人間「空間系のFX、シンセを3種類入れたバージョンを作ってみて。」→ 残響と広がり（エコーなし）をまとった3種のシンセを足した版

S = Song("99", "u16-11-rapi", "赤い灯の在りか（仮）", "Where the Red Light Burns", 148, 4, "E", "minor", "ひんやりした芯のあるポップロック（148・ハーフタイムのA・眠れない辞書の形を見本に）")
NT.setup(S)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3

HK = ["Em", "Cmaj7", "G/B", "D", "Em", "Cmaj7", "Am7", "B7"]
AC = ["Em", "Em/D", "Cmaj7", "Bm7", "Am7", "Bm7", "Cmaj7", "Dsus4", "Em", "Em/D", "Cmaj7", "G/B", "Am7", "D/F#", "Gmaj7", "B7"]
BC = ["Cmaj7", "D", "Bm7", "Em7", "Am7", "Bm7", "Cmaj7", "Dsus4"]
CHO = ["Em", "D/F#", "G", "Cmaj7", "Am7", "Bm7", "Cmaj7", "D", "Em", "D/F#", "G", "B7", "Cmaj7", "Fmaj7", "B7sus4", "Em"]
CH = {"無線": ["Em"] * 2,   # v9: 無線と鼓動だけの所を4→2小節（前奏の最初が -12dB。barGain は2倍までなので、静かな所を短くする）
      "鼓動ふたつ": ["Em", "Cmaj7", "Em", "Cmaj7"], "走り出し": HK, "A1": AC, "B1": BC, "サビ1": CHO, "間奏": HK, "B2": BC, "サビ2": CHO,
      "ソロ": HK + ["Em", "Cmaj7", "G/B", "D", "Am7", "Cmaj7", "Fmaj7", "B7"], "Cメロ": ["Cmaj7", "Bm7", "Am7", "Em7", "Cmaj7", "D", "Bm7", "B7sus4"],
      "落ちサビ": CHO[:8], "ため": ["Cmaj7", "D", "Bm7", "B7"], "大サビ": CHO, "後奏": HK, "一打": ["Em"], "鼓動だけ": ["Em"] * (3 if SPACE else 2)}
KIND = {"無線": "intro", "鼓動ふたつ": "intro", "走り出し": "solo", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "B2": "pre", "サビ2": "chorus",
        "ソロ": "solo", "Cメロ": "bridge", "落ちサビ": "bridge", "ため": "pre", "大サビ": "chorus", "後奏": "solo", "一打": "outro", "鼓動だけ": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {4, 6, 7, 9, 11, 0, 2}

# ================= 旋律（歌の高さで書く）=================
M_A = ["R:0.5 B3:0.5 B3:0.5 D4:0.5 E4:0.5 G4:0.5 E4:0.5 D4:0.5", "F#4:0.5 E4:0.5 D4:0.5 B3:0.5 E4:1 R:1",
       "R:0.5 B3:0.5 D4:0.5 E4:0.5 F#4:0.5 G4:0.5 A4:0.5 G4:0.5", "F#4:0.5 E4:0.5 F#4:0.5 D4:0.5 B3:1 R:1",
       "R:0.5 E4:0.5 E4:0.5 G4:0.5 B4:0.5 A4:0.5 G4:0.5 A4:0.5", "B4:0.5 B4:0.5 A4:0.5 G4:0.5 E4:1 R:1",
       "R:0.5 G4:0.5 G4:0.5 F#4:0.5 E4:0.5 D4:0.5 E4:1", "B3:0.5 D4:0.5 E4:0.5 F#4:0.5 E4:1 R:1",
       "R:0.5 B4:0.5 B4:0.5 A4:0.5 G4:0.5 A4:0.5 B4:0.5 D5:0.5", "C5:0.5 C5:0.5 B4:0.5 A4:0.5 B4:1 R:1",
       "R:0.5 G4:0.5 A4:0.5 B4:0.5 G4:0.5 E4:0.5 G4:0.5 A4:0.5", "B4:0.5 A4:0.5 G4:0.5 F#4:0.5 E4:1.5 R:0.5",
       "R:0.5 E4:0.5 G4:0.5 B4:0.5 E5:0.5 D5:0.5 B4:0.5 A4:0.5", "B4:0.5 G4:0.5 A4:0.5 B4:0.5 R:2",
       "R:1 D5:0.5 C5:0.5 B4:2", "A4:0.5 B4:2.5 R:1"]
M_B1 = ["C5:0.5 B4:0.5 C5:0.5 D5:0.5 E5:0.5 D5:0.5 C5:1", "B4:0.5 A4:0.5 B4:0.5 C5:0.5 D5:0.5 B4:0.5 G4:1",
        "C5:0.5 C5:0.5 D5:0.5 E5:0.5 F#5:0.5 E5:0.5 D5:1", "C5:0.5 B4:0.5 C5:0.5 D5:0.5 E5:1 R:1",
        "E5:0.5 D5:0.5 E5:0.5 F#5:0.5 G5:0.5 F#5:0.5 E5:1", "D5:0.5 E5:0.5 F#5:0.5 E5:0.5 D5:1 R:1",
        "R:1 D5:0.5 E5:0.5 F#5:0.5 G5:1.5", "F#5:0.5 E5:0.5 B4:1 R:2"]
M_B2 = list(M_B1)
M_B2[1] = "B4:0.5 A4:0.5 B4:0.5 C5:0.5 D5:0.5 B4:0.5 R:1"
M_B2[4] = "E5:0.5 E5:0.5 D5:0.5 E5:0.5 F#5:0.5 G5:0.5 F#5:0.5 E5:0.5"
C1 = ["B4:0.5 G5:1.5 E5:1 R:1", "R:0.5 E5:0.5 F#5:0.5 G5:0.5 F#5:0.5 E5:0.5 D5:0.5 E5:0.5",
      "F#5:0.5 F#5:0.5 G5:0.5 A5:0.5 G5:0.5 F#5:0.5 E5:1", "D5:0.5 E5:0.5 D5:0.5 B4:0.5 C5:1 R:1",
      "R:0.5 C5:0.5 D5:0.5 E5:0.5 G5:0.5 F#5:0.5 E5:0.5 D5:0.5", "E5:0.5 E5:0.5 D5:0.5 B4:0.5 D5:1 R:1",
      "R:0.5 B4:0.5 C5:0.5 D5:0.5 E5:2", "F#5:0.5 E5:0.5 D5:0.5 C5:0.5 B4:1 R:1",
      "R:0.5 E5:0.5 G5:0.5 A5:0.5 G5:0.5 E5:0.5 D5:0.5 E5:0.5", "G5:0.5 G5:0.5 F#5:0.5 E5:0.5 D5:1 R:1",
      "R:0.5 D5:0.5 D5:0.5 E5:0.5 F#5:0.5 E5:0.5 D5:0.5 C5:0.5", "B4:0.5 C5:0.5 B4:0.5 A4:0.5 G4:1 R:1",
      "R:0.5 C5:0.5 C5:0.5 C5:0.5 D5:0.5 E5:0.5 G5:0.5 E5:0.5", "F5:0.5 F5:0.5 E5:0.5 C5:0.5 A4:1 R:1",
      "R:1 B4:0.5 E5:2.5", "F#5:0.5 E5:0.5 D5:0.5 B4:0.5 E5:2"]
C2 = list(C1)
C2[4] = "R:0.5 C5:0.5 D5:0.5 E5:0.5 G5:0.5 F#5:0.5 E5:1"
C2[8] = "R:0.5 E5:0.5 G5:0.5 A5:0.5 G5:0.5 E5:0.5 D5:1"
C2[10] = "R:0.5 D5:0.5 E5:0.5 F#5:0.5 E5:0.5 D5:0.5 C5:1"
C2[13] = "F5:0.5 F5:0.5 E5:0.5 C5:0.5 A4:0.5 C5:0.5 R:1"
C2[14] = "R:1 B4:0.5 C5:0.5 D5:2"; C2[15] = "E5:0.5 F#5:0.5 E5:0.5 G5:2.5"          # 終わりだけ高くのばす
CB = list(C1)
CB[8] = C2[8]; CB[14] = "R:0.5 B4:0.5 C5:0.5 D5:0.5 E5:2"; CB[15] = "G5:0.5 F#5:0.5 D5:0.5 E5:2.5"
M_CM = ["R:0.5 B4:0.5 B4:0.5 C5:0.5 D5:0.5 E5:0.5 D5:0.5 C5:0.5", "B4:0.5 A4:0.5 B4:0.5 C5:0.5 B4:0.25 A4:0.25 G4:0.25 A4:0.25 B4:0.5 A4:0.5",
        "R:0.5 G4:0.5 A4:0.5 B4:0.5 D5:0.5 C5:0.5 B4:0.5 A4:0.25 B4:0.25", "C5:0.5 B4:0.5 A4:0.5 B4:0.5 C5:0.5 D5:1.5",
        "R:0.5 E5:0.5 E5:0.5 D5:0.5 C5:0.5 D5:0.5 E5:0.5 F#5:0.5", "G5:0.5 F#5:0.5 E5:0.5 D5:0.5 C5:0.5 D5:0.5 R:1",
        "R:1 B4:1 C5:1 D5:1", "E5:0.5 D5:0.5 B4:0.5 A4:0.5 B4:2"]
M_OC = ["R:0.5 E4:0.5 G4:0.5 A4:0.5 B4:2", "A4:0.5 G4:0.5 F#4:0.5 G4:1.5 R:1",
        "R:0.5 B4:0.25 B4:0.25 A4:0.5 G4:0.5 A4:0.5 B4:0.5 D5:0.5 C5:0.5", "C5:0.5 B4:0.5 A4:0.5 G4:1.5 R:1",
        "R:0.5 E4:0.5 G4:0.5 B4:0.5 C5:0.5 B4:0.5 A4:1", "G4:0.5 A4:0.5 B4:0.5 A4:0.5 F#4:1 R:1",
        "R:1 G4:1 A4:1 B4:1", "D5:0.5 C5:0.5 B4:0.5 A4:0.5 B4:2"]
HOOK = ["E4:0.5 B4:0.5 E5:0.5 G5:1 R:0.5 F#5:0.5 E5:0.5", "D5:0.5 E5:0.5 B4:1 R:1 G4:0.5 A4:0.5",
        "B4:0.5 D5:0.5 G5:0.5 B5:1 R:0.5 A5:0.5 G5:0.5", "F#5:1 D5:0.5 A4:0.5 F#5:2",
        "E4:0.5 B4:0.5 E5:0.5 G5:1 R:0.5 F#5:0.5 E5:0.5", "D5:0.5 E5:0.5 G5:1 F#5:0.5 E5:0.5 D5:1",
        "C5:0.5 E5:0.5 A5:0.5 G5:0.5 E5:1 C5:1", "D#5:1 F#5:0.5 A5:0.5 B5:2"]
SOLO = HOOK + ["E5:0.25 F#5:0.25 G5:0.5 B5:1 A5:0.5 G5:0.5 E5:1", "D5:0.5 E5:0.5 G5:0.5 F#5:0.5 E5:2",
               "B4:0.25 D5:0.25 G5:0.5 B5:0.5 A5:0.5 G5:1 D5:1", "F#5:2 A5:1 F#5:1",
               "C5:0.5 E5:0.5 A5:1 G5:0.5 E5:0.5 C5:1", "E5:0.5 G5:0.5 C6:1 B5:0.5 G5:0.5 E5:1",
               "F5:0.5 A5:0.5 C6:1 A5:0.5 F5:0.5 C5:1", "D#5:0.5 F#5:0.5 A5:0.5 B5:2.5"]
CALL = "R:2 E5:0.5 G5:0.5 B5:0.5 E5:0.5"                          # 鼓動がふたつになる所の、主役の短い呼びかけ（4音）
ANS = ["R:4", "R:1 E5:0.5 F#5:0.5 G5:1.5 R:0.5", "R:4", "R:1 D5:0.5 E5:0.5 B4:1.5 R:0.5"]   # 間奏: 無線の問いかけに主役が答える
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
def GV(ls, o): return [gal(l, i + o) for i, l in enumerate(ls)]
def GV2(ls, o): return [gal(gal(l, i + o), i + o + 1) for i, l in enumerate(ls)]       # 午前零時の招待状と旋律のリズムが 57% → 2つ重ねて形を変える
M_A = GV2(M_A, 2); M_B1 = GV2(M_B1, 1); M_B2 = GV2(M_B2, 3); C1 = GV2(C1, 1); C2 = GV2(C2, 3); CB = GV2(CB, 1); M_OC = GV2(M_OC, 1)
MEL = {"無線": ["R:4"] * 2, "鼓動ふたつ": ["R:4", CALL, "R:4", CALL], "走り出し": HOOK, "A1": M_A, "B1": M_B1, "サビ1": C1, "間奏": ["R:4"] * 8, "B2": M_B2, "サビ2": C2,
       "ソロ": SOLO, "Cメロ": M_CM, "落ちサビ": M_OC, "ため": ["R:4"] * 4, "大サビ": CB, "後奏": HOOK, "一打": ["R:4"], "鼓動だけ": ["R:4"] * (3 if SPACE else 2)}
for _k, _v in MEL.items():
    assert len(_v) == len(CH[_k]), (_k, len(_v))
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1]) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)
for _l in ANS: assert abs(sum(float(x.split(":")[1]) for x in _l.split()) - 4) < 1e-6, _l

# 歌詞（1小節の音の数＝かなの数。「っ」「ー」なし・曲名の言葉（あかいひ・ありか）なし）
CH1 = ["うつよ", "あなたのために", "ふるえるゆびは", "みせないで", "わたしのなかの", "もうひとり", "せなかを", "おしてくる"]
LYR = {"A1": ["くずれたまちに", "あさがくる", "ならぶあしおと", "そろえたら", "たまをかぞえて", "まえをみる", "こえはひくく", "ゆるがずに",
              "いつもれいせい", "そういわれ", "わらうことさえ", "ためらうの", "むねのおくでは", "だれかが", "もえて", "いる"],
       "B1": ["まよわないのが", "わたしのやくめ", "ふりかえらずに", "すすむだけ", "けれどあなたの", "ひとことで", "こころが", "ゆれる"],
       "サビ1": CH1 + ["まもりたいもの", "ひとつずつ", "かぞえるほどに", "つよくなる", "かさなるむねの", "おとをきき", "もう", "まよわない"],
       "B2": ["にぎやかなこと", "ひをあいすこ", "ふたりのあいだ", "たつわたし", "ためいきまじりの", "ゆうぐれも", "わるくは", "ないね"],
       "サビ2": ["うつよ", "よがあけるまで", "こぼれたなみだ", "ふりはらい", "あかいぬのを", "ひるがえす", "あのひの", "こえがする",
               "ゆけとわらう", "だれかのて", "いまもかたに", "ぬくもりが", "ひとりじゃないと", "きづいたから", "まえを", "むけるよ"],
       "Cメロ": ["もしもわたしが", "わたしでなくなるひも", "あなたはなまえを", "よんでくれる", "そのこえだけを", "しるべにして", "かえる", "ばしょがある"],
       "落ちサビ": ["あなたが", "いるから", "わたしはわたしで", "いられる", "むねのおくで", "もえるもの", "いまも", "きえないで"],
       "大サビ": CH1 + ["ながいよるを", "こえたさき", "さんにんぶんの", "かげがのび", "いつかあなたに", "いえるまで", "このてで", "まもるよ"]}
BAD = [(_k, _j, _w, len(morae(_w)), sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))) for _k, _v in LYR.items() for _j, _w in enumerate(_v)
       if len(morae(_w)) != sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))]
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
assert not any(("あかいひ" in w or "ありか" in w) for v in LYR.values() for w in v)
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
# v8: 眠れない辞書と同じ音色（nikke_tone）。この曲では主役の高い所を 5.0kHz までにして、少しだけ冷たく（1.4kHz +0.4dB）
LEAD = NT.lead(S, lp=5000, bright=0.4)
KL, KR = NT.piano(S)
PAD = NT.pad(S)
BASS = NT.bass(S)
# 2026-12-14 人間「ラピはギター参考の音3、レッドフードは11をつかってみて」
# v12: 人間「ラピ曲ちょっと歪み強いな。これもシンセの音調整みたいにやって。」→ 歪みの入力を 0.4 → 0.22 に浅く。
#   シンセと同じ考えで音色を整える: 見本3の EQ（300Hz -2.5・1kHz +1.5）はそのまま、ざらつく 3.2kHz を -2.5dB、5.5kHz から上を -3dB、6.5kHz から上を切る
GT3_FX = [{"type": "eq", "low": 0, "mid": -2.5, "midHz": 300, "high": 0}, {"type": "eq", "low": 0, "mid": 1.5, "midHz": 1000, "high": -1.5},
          {"type": "peq", "freq": 3200, "gain": -2.5, "q": 1.4}, {"type": "hshelf", "freq": 5500, "gain": -3}, {"type": "filter", "kind": "lowpass", "freq": 6500, "q": 0.6}]
GL, GR = NT.guitars(S, sample=3, gainDb=-9, drive=0.22, fx=GT3_FX)
TECH = _os.environ.get("TECH") == "1"   # 2026-12-14 人間「参考の1から11を使う場合はギターサウンドにカッティング、チョーキング、スライドを入れたバージョンも作ってみて」
LG = NT.tech_lead(S, 3, drive=0.22, fx=GT3_FX) if TECH else None
SL, SR = G2.Strummer(GL, S, 2111), G2.Strummer(GR, S, 2112)
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.022, pan=0, reverb=0.3)
# オリジナルの FX ①無線のざらつき: ホワイトノイズの「シュッ」を、電話の声のような帯域だけ通す（低い所と高い所を切り、1.7kHz を持ち上げる）
RADIO = S.track("FX: 無線のざらつき", "pad", patch="fxRiser", volume=0.02, pan=-0.15, reverb=0.12,
                fx=[{"type": "filter", "kind": "highpass", "freq": 1000, "q": 0.9}, {"type": "filter", "kind": "lowpass", "freq": 2600, "q": 0.9},
                    {"type": "eq", "low": -6, "mid": 4, "midHz": 1700, "high": -4}])
# オリジナルの FX ②鼓動: 808 の低い「ドクン・ドクン」。2つめは 16分遅らせ、少し明るく、残響を足して「胸の奥のもうひとり」に
HB1 = S.track("FX: 鼓動", "sub808", volume=0.13, pan=0.0, fx=[{"type": "filter", "kind": "lowpass", "freq": 160, "q": 0.7}])
HB2 = S.track("FX: もうひとつの鼓動", "sub808", volume=0.1, pan=0.12, reverb=0.3,
              fx=[{"type": "filter", "kind": "lowpass", "freq": 420, "q": 1.2}, {"type": "eq", "low": -2, "mid": 3, "midHz": 240, "high": 0},
                  {"type": "plate", "mix": 0.22, "size": 1.6, "tone": -0.3}])
# オリジナルの FX ③逆回しの赤い残響
class _Mute:                                                     # 空間のシンセ版: 15 チャンネルに収めるため、逆回しの赤い残響は鳴らさない（変わり目は3種のシンセの残響でつなぐ）
    def bar(self, *a, **k): pass
REV = _Mute() if SPACE else S.track("FX: 逆回しの赤い残響", "guitar", patch="kfbReverseSwell", volume=0.03, pan=0, reverb=0.3, modulate=False,
              fx=[{"type": "filter", "kind": "lowpass", "freq": 4200, "q": 0.6}, {"type": "reverb", "mix": 0.2}])
if SPACE:                                                        # 空間系のシンセ3種（どれも残響＋広がり。とがる高い所は切る。エコーは使わない）
    SPC = lambda lp, wet, wd: [{"type": "filter", "kind": "highpass", "freq": 200, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": lp, "q": 0.5},
                               {"type": "plate", "mix": wet, "size": 2.2, "tone": -0.2}, {"type": "reverb", "mix": wet}, {"type": "widen", "mix": wd}]
    SY1 = S.track("シンセ1: 夜空の粒（高い所の分散和音）", "keys", patch="surgeKeysNanowaveWithNimbus", volume=0.03, pan=0.25, reverb=0.5, fx=SPC(6000, 0.34, 0.5))
    SY2 = [S.track(f"シンセ2: 和音の壁{i + 1}", "pad", patch="modernSupersaw", volume=0.012, pan=(-0.6, 0.6, 0.0)[i], reverb=0.4, fx=SPC(5200, 0.24, 0.55)) for i in range(3)]
    # シンセ3 は「うしろの広がり」の3本をうねるパッドに入れかえて使う（パート別の書き出しが 15 チャンネルまでのため、新しいチャンネルを増やさない）
    for _i, _t in enumerate(PAD):
        _t.role = f"シンセ3: うねる夜明け{_i + 1}"
    SY3 = PAD
HBEAT = "E1:0.25 R:0.25 E1:0.25 R:1.25 E1:0.25 R:0.25 E1:0.25 R:1.25"           # 1小節に2回（ドクン・ドクン）
HBEAT2 = "R:0.25 E1:0.25 R:0.25 E1:0.25 R:1 R:0.25 E1:0.25 R:0.25 E1:0.25 R:1"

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
    if TECH and pr and S.scene_of(b)[3] == "chorus":                   # テクニック版: サビの右のギターはカッティング（16分で振り、ブラッシングの「チャッ」を混ぜる）
        if pl: SL.bar(b, pl, sh_open(b), feel=fe)
        SR.bar(b, NT.CUT[b % 2], TRI[0], feel=16); return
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

ST_A = ("D-------D-u-D---", "D-------D-----u-")                 # A: すき間の多いかき鳴らし（ハーフタイムに合わせて）
ST_B = ("D-u-D-u-D-u-D-u-", "D-u-D-u-D-u-D---")                 # B: 8分のかき鳴らし（見本の1つめ）
ST_C = ("D---D--uD-D---Du", "D-D---DuD--uD---", "D---D-D-D--uD-Du", "D-D-D--uD---D-Du")   # サビ: 16分で振る（間をあけて）
BA = (("x-------x-x-----", "0 0 4"), ("x-----x-----x---", "0 2 0"))
BB = (("x-x-x-x-x-x-x-x-", "0 0 2 2 4 4 2 2"), ("x-x-x-x-x-x-x-xx", "0 0 2 2 4 4 7 4 2"))
BCH = (("x-xx--x-x-xx--x-", "0 0 7 0 0 0 7 4"), ("x-x--x-xx-x--x-x", "0 7 4 0 0 4 2 a"),
       ("x-xx--x-x-x-x-x-", "0 0 7 4 0 2 4 7"), ("x--x-xx-x-x--x--", "0 0 4 2 0 7 4"))
LIB = Library(seed=2111); TR = _rnd.Random(2111)
RUN = [dict(k="X.......X.X.....", s="....X.......X...", h=NO, t="4...4...4...4.4.", c="r.r.r.r.r.r.r.r."), dict(k="X.......X.X...X.", s="....X.......X.X.", h=NO, t="4...4...4...44..", c="r.r.r.r.r.r.r.u.")]
GA_ = [dict(k="X.........X.....", s=NO, h="x...x...x...x..."), dict(k="X.........X...x.", s=NO, h="x...x...x...x.o.")]
GA = [dict(k="X.........X.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="X.....X...X.....", s="........X......o", h="x.x.x.x.x.x.xOx.")]
GAR = [dict(k="X.........X.....", s="........X.......", h=NO, c="r...r...r...r..."), dict(k="X.....X...X.....", s="........X.....o.", h=NO, c="r...r...r...u...")]
GB = [dict(k="X...X...X...X...", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X...X...X...X.X.", s="....X.......X.X.", h="x.x.x.x.x.x.x...")]
G1 = [dict(k="X...X.X.X...X.X.", s="....X.......X...", h="x.x.x.x.x.x.x.xO"), dict(k="X...X.X.X...X...", s="....X.......X..o", h="x.x.x.x.x.x.xOx.")]
G2_ = [dict(k="X...X.X.X...X.X.", s="....X.......X...", h=NO, c="r.r.r.r.r.r.r.r."), dict(k="X...X.X.X...X...", s="....X.......X..o", h=NO, c="r.r.r.r.r.r.r.u.")]
GBIG = [dict(k="X...X.X.X...X.X.", s="....X.......X...", h="x.x.x.x.x.x.x.xO", c="u...u...u...u..."), dict(k="X...X.X.X...X...", s="....X.......X..o", h="x.x.x.x.x.x.xOx.", c="u...u...u...u...")]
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
    if n == "無線":                                          # 夜明け前の無線と、鼓動ひとつ
        RADIO.bar(b, ("A4:1 R:1.5 A4:0.5 R:1", "R:2 A4:1.5 R:0.5", "A4:0.5 R:0.5 A4:0.5 R:2.5", "R:1 A4:2 R:1")[i]); HB1.bar(b, HBEAT)
        held(PAD, b, 60, "?:4")                              # v2: 前奏が小さすぎた → はじめから広がりを敷き、2小節めからピアノの低い音
        if i >= 1: KL.bar(b, f"{N(bnote(b, 40))}:4")
        if i == 1: SR.arp(b, "----0---3-1---2-", sh_open(b))      # v9: 辞書と同じく、クリーンギターの分散和音が無線の向こうから入る
    elif n == "鼓動ふたつ":                                   # 2つめの鼓動が重なり、ベースとギターが入る
        HB1.bar(b, HBEAT); HB2.bar(b, HBEAT2); held(PAD, b, 62, "?:4")
        BASS.bar(b, f"{N(bnote(b))}:2 {N(bnote(b))}:2"); SL.bar(b, "D---------------", sh_open(b))
        if i >= 2: SR.arp(b, "0---2---1---3---", sh_open(b))
        if last: REV.bar(b, "R:2 C4:2"); RIS.bar(b, "C4:4")
    elif n in ("走り出し", "後奏"):                            # 三人がそろって走り出す（主役が低い所から跳ね上がる）
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4], fe=16); bline(b, *BCH[i % 4]); drum(b, RUN, fill=fill_at(i, L), crash_=i in (0, 4), i=i)
        held(KR, b, 67, "R:0.5 ?:1, R:0.5 ?:2,"); kl(b, "push"); held(PAD, b, 64, "?:4")
        if n == "後奏" and last: REV.bar(b, "R:2 C4:2")
    elif n == "A1":                                         # 崩れた街・冷静な顔: ハーフタイム。前半はキックとハイハットとギター1本、後半はライドとピアノ
        if i < 8:
            SL.bar(b, ST_A[i % 2], sh_open(b)); bline(b, *BA[i % 2]); drum(b, GA_ if i < 4 else GA, fill="lin4" if i == 7 else None, i=i)
            if i >= 4: kl(b, "long")
            if i in (0, 4): RADIO.bar(b, "R:3 A4:0.5 R:0.5")
        else:
            SL.bar(b, ST_A[i % 2], lo_of(b)); SR.arp(b, ("0-3-1-4-2---3-1-", "1-4-2---0-3-4-2-")[i % 2], sh_open(b)); bline(b, *BA[i % 2])
            drum(b, GAR, fill=fill_at(i, L) if i % 4 == 3 else None, crash_=i == 8, i=i); kl(b, "half"); held(KR, b, 64, "R:1 ?:1, R:1 ?:1,")
            if i >= 12: HB2.bar(b, HBEAT2)                  # 胸の奥では誰かが燃えている: もうひとつの鼓動だけが聞こえる
    elif n in ("B1", "B2"):                                 # B: 8分のかき鳴らしで上がっていく。最後で一度止まる
        strum(b, ST_B[i % 2], ST_B[(i + 1) % 2]); drum(b, GB, fill=fill_at(i, L) if not last else None, crash_=i == 0, i=i); bline(b, *BB[i % 2])
        kl(b, "half"); held(KR, b, 64 + i // 3, "?:2, ?:2,"); held(PAD, b, 62, "?:4")
        if i == L - 2: RIS.bar(b, "D4:8")
        if n == "B2" and i < 4:                             # にぎやかな子と火を愛す子: ギターの左右のかけ合い
            SL.bar(b, "D---D-u-........", sh_open(b)); SR.bar(b, "........D-u-D-u-", TRI[0] or sh_open(b))
        if last:                                            # 「ゆれる」「ないね」のあと3拍めで全員止まる
            SL.bar(b, "D---D-u-........", sh_open(b)); SR.bar(b, "D---D-u-........", TRI[0] or sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:1.5 R:2.5")
            put_bar(D, b, dict(k="X.......X.......", s="....X...........", h=NO, t=NO, c=NO)); REV.bar(b, "R:2 C4:2"); HB1.bar(b, "R:2 E1:0.25 R:0.25 E1:0.25 R:1.25")
    elif n in ("サビ1", "サビ2", "大サビ"):
        pats = {"サビ1": G1, "サビ2": G2_, "大サビ": GBIG}[n]
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4], fe=16); bline(b, *BCH[i % 4])
        drum(b, pats, fill=fill_at(i, L) if not (n == "大サビ" and last) else None, crash_=i in (0, 4, 8, 12), i=i)
        kl(b, "push"); held(KR, b, 67, "R:0.5 ?:1, R:0.5 ?:2,"); held(PAD, b, 64, "?:4")
        if n != "サビ1" and i % 4 == 0: HB2.bar(b, "R:3 E1:0.25 R:0.25 E1:0.25 R:0.25")     # サビ2・大サビ: もうひとつの鼓動を足す
        if n == "大サビ" and last:
            SL.bar(b, "D---------------", sh_open(b)); SR.bar(b, "D---------------", sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:4")
            put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c="C..............."))
    elif n == "間奏":                                        # 無線の問いかけ → 主役の答え
        strum(b, ST_A[i % 2], ST_A[(i + 1) % 2]); bline(b, *BA[i % 2]); drum(b, GINT, fill="lin8" if last else None, crash_=i == 0, i=i)
        kl(b, "half"); held(PAD, b, 64, "?:4")
        if i % 2 == 0: RADIO.bar(b, "A4:0.5 R:0.5 A4:1 R:2")
        if ANS[i % 4] != "R:4": LEAD.bar(b, phrase(ANS[i % 4], "fan"))
        if last: REV.bar(b, "R:2 C4:2")
    elif n == "ソロ":                                        # もうひとりが前に出る: 主役のソロに逆回しの赤い残響を重ねる
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4], fe=16); bline(b, *BCH[i % 4]); drum(b, G1 if i < 8 else GBIG, fill=fill_at(i, L) if i % 8 == 7 else None, crash_=i in (0, 8), i=i)
        kl(b, "push"); held(PAD, b, 64, "?:4")
        if i % 4 == 3: REV.bar(b, "R:2 C4:2")
        if i >= 8: HB2.bar(b, HBEAT2)
    elif n == "Cメロ":                                       # わたしがわたしでなくなっても: 音の種類を減らしていく
        kl(b, "long"); held(KR, b, 64, "?:2, ?:2,")
        if i < 4: bline(b, *BA[0]); SL.bar(b, "D---------------", sh_open(b)); put_bar(D, b, dict(k="X.........X.....", s=NO, h=NO, t=NO, c="r...r...r...r..."))
        elif i < 6:                                          # v2: 急に -3dB 小さくなった → 少しずつ減らす。v6（空間のシンセ版でまだ -3dB）: 4・5小節めはキックとライドを残し、ベースはのばしに
            BASS.bar(b, f"{N(bnote(b))}:4"); held(PAD, b, 62, "?:4"); SL.bar(b, "D-------D-------", sh_open(b))
            put_bar(D, b, dict(k="X.........X....." if i == 4 else "X...............", s=NO, h=NO, t=NO, c="r...r...r...r..." if i == 4 else "r.......r......."))
        else:
            held(PAD, b, 62, "?:4")
            if i == 6: put_bar(D, b, dict(k=NO, s=NO, h=NO, t=NO, c="r..............."))
        if last: RIS.bar(b, "C4:4")
    elif n == "落ちサビ":                                     # ピアノと鼓動だけ
        held(KR, b, 64, "?:2, ?:2,"); kl(b, "long"); HB1.bar(b, HBEAT)
        if i >= 4: HB2.bar(b, HBEAT2)
        if last: put_bar(D, b, dict(k=NO, s="........o.o.oOOO", h=NO, t=NO, c=NO)); REV.bar(b, "R:2 C4:2")
    elif n == "ため":                                         # 大サビの前: 鼓動が速くなって全員が戻る
        held(PAD, b, 64, "?:4"); kl(b, "half"); HB1.bar(b, HBEAT if i < 2 else " ".join(["E1:0.25 R:0.25"] * 8))
        BASS.bar(b, " ".join([f"{N(bnote(b))}:0.5"] * 8) if i >= 2 else f"{N(bnote(b))}:4")
        put_bar(D, b, dict(k="X...X...X...X..." if i < 2 else "X.X.X.X.X.X.X.X.", s=("........X.......", "....X.......X...", "....X...X...X...", "X.X.X.X.XxXxXXXX")[i],
                           h=NO, t=NO, c="r.r.r.r.r.r.r.r." if i == 1 else NO))
        if i >= 2: strum(b, ST_B[0], ST_B[1])
        if i == 0: RIS.bar(b, "D4:16")
    elif n == "一打":                                        # 全員で1打（のばして余韻）
        SL.bar(b, "D---------------", sh_open(b)); SR.bar(b, "D---------------", sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:3 R:1")
        held(PAD, b, 64, "?:8"); held(KR, b, 64, "?:6"); KL.bar(b, f"{N(bnote(b, 45))}:6")
        put_bar(D, b, dict(k="X...............", s="X...............", h=NO, t="4...............", c="C..............."))
    elif n == "鼓動だけ":                                     # 2つめの鼓動だけが2つ鳴って止まる
        if i == 0: HB2.bar(b, "R:1 E1:0.25 R:0.25 E1:0.25 R:2.25")
if SPACE:
    for b in range(S.nb):
        n, i, L, kd = S.scene_of(b)
        ch = S.chords[b]; tones = sorted(set(x % 12 for x in voice(ch, 60, 4)))
        up = [76 + ((t - 76) % 12) for t in tones]; up = sorted(up)
        arp = " ".join(f"{N(up[k % len(up)] + (12 if k % 8 >= 4 else 0))}:0.5" for k in (0, 1, 2, 3, 2, 1, 3, 0))   # 上がって下がる（なぞるだけにしない順）
        if (n == "A1" and i >= 8) or n in ("B1", "B2", "Cメロ", "後奏") or (n == "ソロ" and i < 8):
            SY1.bar(b, arp if n != "Cメロ" else " ".join(x.replace(":0.5", ":1") for x in arp.split()[:4]))
        if n in ("サビ1", "サビ2", "大サビ", "ソロ") or (n == "走り出し" and i >= 4): held(SY2, b, 64, "?:4")
        if n in ("無線", "鼓動ふたつ", "間奏", "落ちサビ", "ため", "Cメロ", "一打"):     # v5b: Cメロははじめから敷く（途中で -3dB 下がったため）。終わりは一打の1小節だけ（最後で急に下がったため）
            held(SY3, b, 60, "?:4")
        if n == "Cメロ" and i >= 4: held(SY2, b, 60, "?:4")    # ドラムが抜ける所を和音の壁でうすく支える
if TECH:                                                        # テクニック版: 句の終わりの小節と間奏に、スライドで入りチョーキングで上げたまま止めるリードギター
    _lk = 0
    for b in range(S.nb):
        n, i, L, kd = S.scene_of(b)
        if (kd == "chorus" and i % 4 == 3 and i != L - 1) or (n == "間奏" and i % 2 == 1):
            LG.bar(b, NT.lick(S, b, SCL, _lk, voice, N)); _lk += 1
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.desc = ("仮: 眠れない辞書の形を見本にした NIKKE の曲の1曲め（冷静な部隊のリーダー。胸の奥の赤い「もうひとり」）。148・ホ短調（転調なし）。ハーフタイムのA、サビで走る。"
          "オリジナルの FX「無線のざらつき」「もうひとつの鼓動」「逆回しの赤い残響」。主役は kfbSquareLead を冷たく芯のある音に調整。"
          "無線と鼓動ひとつで始まり、鼓動がふたつになって走り出す。最後は全員の1打のあと、2つめの鼓動だけが鳴って止まる。自作")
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
FG = {"無線": 2.6, "鼓動ふたつ": 2.2, "走り出し": 1.8, "A1": 2.5, "B1": 1.8, "サビ1": 1.8, "間奏": 2.0, "B2": 1.8, "サビ2": 1.9, "ソロ": 1.7, "Cメロ": 2.4,
      "落ちサビ": 2.4, "ため": 2.0, "大サビ": 2.1, "後奏": 1.9, "一打": 2.0, "鼓動だけ": 2.4}
FG.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("FG", "").split(",") if "=" in x)})
final_gain(path, FG)
scene_gain(path, S, {"A1": 0.85, "サビ1": 1.1, "サビ2": 1.13, "Cメロ": 0.9, "落ちサビ": 0.85, "大サビ": 1.22}, only=lambda p: "主役" not in p["role"])
scene_gain(path, S, {"無線": 3.0, "鼓動ふたつ": 1.7})   # v2: 前奏の最初の4秒が -13.5dB → 上げる              # 前奏はパートの音量で上げる（仕上げで上げると走り出しで鳴っている音が急に下がるため）
js = load(path); drum_center(js); js["human"] = 0.35; js["guitarWobble"] = False; js["diGuitar"] = "emily"; js["swing"] = 0.0; js["swing16"] = 0.0    # v8: 辞書のまっすぐな8分に
# v4: B〜サビの8小節で採点をくらべ、ギター -4dB が 7.64 → 7.71。前奏の最初の4秒が -9.8dB → さらに上げる
MIXDB = {"リードギター": -1.0, "指弾き": -4.0,   # v9: ミックスダウンでベース +0.8〜+1.3dB → 台本に書き戻す
          "ピアノ": 0.0, "ギター": -1.8, "主役": 4.0,   # v9: BGM のミックスダウンで主役 -2dB → 半分を台本に
            # v8: 辞書の音色（主役は重ねが入り、ピアノはアコースティック）
          "FX: 無線": 3.0, "FX: 鼓動": 2.0, "FX: もうひとつ": 2.0, "FX: 逆回し": 1.0, "シンセ1": 2.0, "シンセ2": 0.0, "シンセ3": 1.0, "うしろの広がり": -1.0 - (2.0 if SPACE else 0), "上がっていく": -0.4}
if VOCAL:
    for _k in ("ギター", "ピアノ", "うしろの広がり"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
save(path, js)
if VOCAL:                                                                          # 調声（この曲用）: クールの声で、低く落ち着いて。サビの頭だけ強く、Cメロと落ちサビは近く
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
    voice_by_scene(path, S, {}, default="cool")
    harmony(path, S, [("大サビ", 8, 15, Key("E", "minor", 4))], steps=2, vol=0.22)
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
js = load(path)
import tone_lib                                                                   # 2026-12-14 音色の調整（tone_shape.py が決めた EQ・コンプ）を入れる
tone_lib.apply(path, _os.environ.get("TONE"))
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)

