# U16-09「芦毛のサクラ前線」（仮）— 2026-12-12 人間「眠れない辞書みたいな曲を作りましょう。コンセプトは杏仁亭、サクラさん。オグリキャップのコスプレをしてます」
#   人間「同人誌即売会の屋号ですね」（杏仁亭＝即売会のサークルの屋号）。歌詞は先に見せて「よい」。
# 眠れない辞書のシンプルさ（主役のシンセ・左右のクリーンギター・指弾きのベース・Naked Drums・目立たない鍵盤）を見本に、136 で書いた新しい曲。
# 物語: 即売会の朝、芦毛の走る子のコスプレをしたサクラさんが、杏仁亭の机に新刊を並べる。借りた夢でも、走る足音はサクラさんのもの。
# この曲だけの音: 蹄の「ぱかぱか」（木をたたいたような音・駆け足のリズム）。主役はトランスのリード（2026-12-12 人間: シンセブラスから候補5つを聞いて「4で１回作ろう」）。
# 形（くじ 1214 の骨組みから）: 前奏（最後のサビの旋律をシンセブラスが先に吹く）→ A1 → B1 → サビ1 → 歌なしのフック → 止まる → B2 → サビ2 → ソロ
#   → Cメロ → 静かな場面（ゲート前）→ 落ちサビ → 立ち上げ（ゲートが開く）→ 大サビ → 歌の最後の音で後奏なしに終わる
# 旋律の芯（くじ）: 跳び下りてから、階段で戻る。崩し: 小節のまん中から入る・6度以上跳び上がってのばす。
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("99", "u16-09-sakura", "芦毛のさくら前線（仮）", "Gray Mare's Cherry Front", 136, 4, "A", "major", "歌もののポップロック（136・2ステップと駆け足・眠れない辞書の形を見本に）")
S.kit = "naked"; S.flags = "--bass finger " + S.flags + " --space room --space-wet 0.12"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.34

CHO = ["Dmaj7", "E/D", "C#m7", "F#m7", "Bm7", "E7sus4", "Amaj7", "C", "Dmaj7", "E/D", "C#m7", "F#m7", "Bm7", "Dm6", "A/E", "E7"]
AC = ["A", "Amaj7/G#", "F#m7", "F#m7/E", "Dmaj7", "C#m7", "Bm7", "E7sus4", "A", "Amaj7/G#", "F#m7", "F#m7/E", "Dmaj7", "E/D", "C#7", "F#m7"]
BC = ["Bm7", "C#m7", "Dmaj7", "E", "Bm7", "C#m7", "Dmaj7", "E7sus4"]
CH = {"出走前": CHO[:8] + ["Dmaj7", "E/D", "C#m7", "E7sus4"], "A1": AC, "B1": BC, "サビ1": CHO, "フック": CHO[:8], "止まる": ["E7sus4", "E7"],
      "B2": BC, "サビ2": CHO, "ソロ": CHO[:8] + ["Dmaj7", "E/D", "F#m7", "E7sus4"],
      "Cメロ": ["F#m7", "C#m7/E", "Dmaj7", "A/C#", "Bm7", "Gmaj7", "E7sus4", "E"], "ゲート前": ["F#m7", "Dmaj7", "Bm7", "E7sus4"],
      "落ちサビ": CHO[:8], "立ち上げ": ["Dmaj7", "E/D", "F#m7", "E7"], "大サビ": CHO[:15] + ["A"], "余韻": ["A"]}
KIND = {"出走前": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "フック": "solo", "止まる": "solo", "B2": "pre", "サビ2": "chorus",
        "ソロ": "solo", "Cメロ": "bridge", "ゲート前": "bridge", "落ちサビ": "bridge", "立ち上げ": "pre", "大サビ": "chorus", "余韻": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {9, 11, 1, 2, 4, 6, 8}

# ================= 旋律（歌の高さで書く）=================
M_C1 = ["E5:0.5 F#4:0.5 G#4:0.5 A4:1 C#5:1.5", "R:0.5 B4:0.5 C#5:0.5 E5:0.5 F#5:1 E5:1",
        "F#5:0.5 E5:0.5 C#5:0.5 B4:0.5 A4:0.5 B4:0.5 C#5:1", "E5:1 D5:0.5 C#5:0.5 B4:0.5 A4:0.5 R:1",
        "D5:0.5 D5:0.5 C#5:0.5 B4:0.5 A4:0.5 D5:0.5 F#5:1", "E5:1 D5:0.5 C#5:0.5 A4:1 B4:0.5 R:0.5",
        "C#5:0.5 C#5:0.5 D5:0.5 E5:0.5 F#5:2", "E5:0.5 D5:0.5 C5:1 B4:1 G4:1",
        "A4:0.5 A4:0.5 B4:0.5 C#5:0.5 E5:0.5 D5:0.5 C#5:1", "B4:0.5 C#5:0.5 A4:0.5 G#4:0.5 E4:1 R:1",
        "F#4:0.5 A4:0.5 C#5:0.5 F#5:0.5 E5:0.5 C#5:0.5 B4:0.5 C#5:0.5", "D5:1 C#5:0.5 B4:0.5 A4:0.5 B4:1 R:0.5",
        "R:0.5 E5:0.5 E5:0.5 D5:0.5 C#5:0.5 B4:0.5 A4:0.5 B4:0.5", "C#5:0.5 D5:0.5 E5:0.5 F5:0.5 E5:1.5 R:0.5",
        "E5:0.5 F#5:0.5 E5:0.5 C#5:0.5 A4:2", "B4:1 A4:1 R:2"]
M_C2 = list(M_C1)
M_C2[1] = "R:0.5 B4:0.5 C#5:0.5 E5:0.5 F#5:1.5 E5:0.5"
M_C2[6] = "C#5:0.5 C#5:0.5 D5:0.5 E5:0.5 F#5:0.5 E5:0.5 D5:0.5 E5:0.5"; M_C2[7] = "E5:3 R:1"
M_C2[10] = "F#4:0.5 A4:0.5 C#5:0.5 E5:0.5 E5:0.5 C#5:0.5 B4:1"
M_C2[14] = "R:1 E5:0.5 C#5:0.5 B4:1 A4:1"; M_C2[15] = "B4:0.5 C#5:0.5 B4:1 G#4:2"
M_BIG = list(M_C1)
M_BIG[13] = "C#5:1 D5:0.5 E5:0.5 F5:1.5 R:0.5"; M_BIG[15] = "E5:0.5 F#4:0.5 G#4:0.5 B4:0.5 A4:2"
M_A1 = ["C#5:0.5 A4:0.5 E4:0.5 F#4:0.5 G#4:0.5 A4:0.5 B4:0.5 C#5:0.5", "B4:1 A4:0.5 G#4:0.5 E4:1 R:1",
        "R:0.5 A4:0.5 A4:0.5 B4:0.5 C#5:0.5 B4:0.5 A4:0.5 F#4:0.5", "A4:0.5 B4:0.5 G#4:0.5 F#4:0.5 E4:1 R:1",
        "R:0.5 F#4:0.5 A4:0.5 D5:0.5 C#5:0.5 A4:0.5 F#4:0.5 A4:0.5", "G#4:0.5 E4:0.5 G#4:0.5 B4:0.5 C#5:1 R:1",
        "R:0.5 D5:0.5 D5:0.5 C#5:0.5 B4:0.5 A4:0.5 F#4:0.5 A4:0.5", "B4:0.5 A4:0.5 B4:0.5 D5:0.5 E5:1 R:1",
        "R:0.5 E5:0.5 C#5:0.5 A4:0.5 E4:0.5 F#4:0.5 G#4:0.5 A4:0.5", "B4:0.5 C#5:0.5 B4:0.5 G#4:0.5 E4:1 R:1",
        "R:1 F#4:0.5 A4:0.5 C#5:0.5 B4:0.5 A4:0.5 F#4:0.5", "G#4:0.5 A4:0.5 B4:0.5 C#5:0.5 B4:1 R:1",
        "D5:0.5 C#5:0.5 A4:0.5 F#4:0.5 A4:0.5 D5:0.5 E5:0.5 F#5:0.5", "E5:0.5 D5:0.5 C#5:0.5 B4:0.5 G#4:1 R:1",
        "G#4:0.5 G#4:0.5 A4:0.5 B4:0.5 C#5:0.5 B4:0.5 G#4:0.5 F4:0.5", "A4:1 F#4:1 R:2"]
M_B1 = ["D5:0.5 D5:0.5 D5:0.5 D5:0.5 F#5:1 E5:0.5 D5:0.5", "C#5:0.5 B4:0.5 C#5:0.5 E5:0.5 G#4:1 R:1",
        "E5:0.5 E5:0.5 E5:0.5 E5:0.5 C#5:1 D5:0.5 E5:0.5", "F#5:0.5 E5:0.5 D5:0.5 B4:0.5 G#4:1 R:1",
        "F#4:0.5 F#4:0.5 F#4:0.5 A4:0.5 B4:0.5 D5:0.5 C#5:0.25 B4:0.25 A4:0.5", "G#4:1.5 A4:0.5 B4:1 R:1",
        "R:0.5 A4:0.5 B4:0.5 C#5:0.5 D5:0.5 E5:0.5 F#5:0.5 E5:0.5", "E5:2 R:2"]
M_B2 = list(M_B1)
M_B2[4] = "F#4:0.5 F#4:0.5 F#4:0.5 A4:0.5 B4:0.5 D5:0.5 C#5:1"; M_B2[5] = "B4:0.5 A4:0.5 G#4:0.5 E4:0.5 G#4:1 R:1"
M_B2[7] = "E5:0.5 D5:0.5 C#5:0.5 B4:0.5 D5:0.5 E5:1.5"
M_CM = ["C#5:0.5 C#5:0.5 B4:0.5 A4:0.5 F#4:0.5 A4:0.5 C#5:0.5 E5:0.5", "E5:0.5 C#5:0.5 B4:0.5 G#4:0.5 E4:1 R:1",
        "R:0.5 F#4:0.5 A4:0.5 D5:0.5 D5:0.5 C#5:0.5 D5:0.5 E5:0.5", "F#5:0.5 E5:0.5 C#5:0.5 B4:0.5 A4:1 R:1",
        "R:0.5 D5:0.5 D5:0.5 C#5:0.5 B4:0.5 A4:0.5 B4:0.5 D5:0.5", "D5:1 B4:0.5 G4:0.5 B4:1 R:1",
        "C#5:0.5 B4:0.5 A4:0.5 A4:0.5 F#5:2", "E5:2 B4:1 R:1"]
M_OC = M_C1[:7] + ["E5:1 D5:1 C5:1 R:1"]
HOOK = ["F#5:0.5 R:0.5 E5:0.5 A4:0.5 B4:0.5 C#5:1 E5:0.5", "F#5:1 E5:0.5 B4:0.5 G#4:1 R:1",
        "E5:0.5 R:0.5 C#5:0.5 G#4:0.5 A4:0.5 B4:1 C#5:0.5", "E5:1.5 C#5:0.5 A4:2",
        "D5:0.5 R:0.5 B4:0.5 F#4:0.5 G#4:0.5 A4:1 B4:0.5", "D5:1 E5:0.5 B4:0.5 A4:1 R:1",
        "C#5:0.5 E5:0.5 A5:0.5 G#5:0.5 E5:0.5 C#5:0.5 B4:1", "G5:1 E5:0.5 C5:0.5 D5:2"]
SOLO_T = ["F#5:1 E5:0.5 C#5:0.5 B4:1 A4:1", "B4:0.5 C#5:0.5 E5:1 D5:1 B4:1", "C#5:0.5 A4:0.5 F#4:1 A4:1 C#5:1", "E5:3 R:1"]
def gal(l, k):                                                 # 旋律のリズムを小節ごとに変える（楓のしおり・合鍵と形が似た → 2026-12-12）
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
GO = int(_os.environ.get("GALO", "0"))
def GV(ls, o): return [gal(l, i + o + GO) for i, l in enumerate(ls)]
M_A1 = GV(M_A1, 0); M_B1 = GV(M_B1, 1); M_B2 = GV(M_B2, 1); M_C1 = GV(M_C1, 2); M_C2 = GV(M_C2, 3); M_BIG = GV(M_BIG, 2); M_CM = GV(M_CM, 1); M_OC = GV(M_OC, 0)
MEL = {"出走前": ["R:4"] * 4 + M_BIG[4:8] + HOOK[:3] + ["E5:2 R:2"], "A1": M_A1, "B1": M_B1, "サビ1": M_C1, "フック": HOOK, "止まる": ["R:4", "R:4"],
       "B2": M_B2, "サビ2": M_C2, "ソロ": HOOK[:4] + [HOOK[4], "D5:0.5 E5:0.5 F#5:1 E5:1 B4:1", HOOK[6], "G5:1.5 E5:0.5 D5:2"] + SOLO_T,
       "Cメロ": M_CM, "ゲート前": ["R:4"] * 4, "落ちサビ": M_OC, "立ち上げ": ["A4:4", "B4:4", "C#5:4", "E5:2 R:2"], "大サビ": M_BIG, "余韻": ["R:4"]}
MEL["出走前"][:4] = ["E5:0.5 F#4:0.5 G#4:0.5 A4:1 C#5:1.5", "R:0.5 B4:0.5 C#5:0.5 E5:0.5 F#5:1 E5:1",            # 大サビの旋律を先に（はじめ4小節はゆったり）
                     "F#5:0.5 E5:0.5 C#5:0.5 B4:0.5 A4:0.5 B4:0.5 C#5:1", "E5:1 D5:0.5 C#5:0.5 B4:0.5 A4:0.5 R:1"]
for _k, _v in MEL.items():
    assert len(_v) == len(CH[_k]), (_k, len(_v))
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1]) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)

# 歌詞（1小節の音の数＝かなの数。「っ」「ー」なし・曲名の言葉なし）
CH1 = ["かけてゆけ", "さくらさん", "ぎんのたてがみ", "なびかせて", "だれかのゆめを", "かりたひも", "あしおとは", "きみのもの"]
LYR = {"A1": ["ぎんいろのかみを", "ゆらして", "きょうもあのこが", "きてくれる", "みみとながいお", "つけたまま", "かいじょうまえの", "あさのれつ",
              "あんにんていの", "さくらさん", "しまのはしの", "ひとつくえ", "しろいしょうぶふく", "ひるがえし", "しんかんならべて", "まつ"],
       "B1": ["きみがなりたい", "あのせなか", "どこまでとおく", "はしるのか", "かりもののなまえじゃ", "なくて", "きみのほはばで", "ね"],
       "サビ1": CH1 + ["おなかすいたら", "ひとやすみ", "あんにんひとさじ", "あまいしろ", "めざしたさきで", "てをふれば", "はるがさく", "ほら"],
       "B2": ["かめらのひかり", "あびながら", "ほんとはすこし", "てれくさい", "うりきれのふだ", "かけたあと", "いつものこえで", "おつかれさま"],
       "サビ2": ["かけてゆけ", "さくらさん", "あしげのかぜを", "みにまとい", "おかわりいつつ", "たいらげて", "まだまだはしれる", "よ",
               "わらいごえごと", "おいかけて", "さくらなみきの", "そのむこう", "なまえのとおり", "さくひまで", "となりで", "みてるね"],
       "Cメロ": ["ほんものじゃないと", "いわれても", "ほんきのめなら", "まけないよ", "かりたゆめでも", "ほどけば", "きみだけの", "いろ"],
       "落ちサビ": ["さくらさん", "ありがとう", "はしるせなかに", "みとれてた", "ほどいたかみの", "そのままも", "きれいだよ", "いつも"],
       "大サビ": CH1 + ["あんにんていの", "つくえごし", "またねとてをふる", "はるのいろ", "きみのきせつが", "くるまで", "いつまでも", "かけてゆけ"]}
BAD = [(_k, _j, _w, len(morae(_w)), sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))) for _k, _v in LYR.items() for _j, _w in enumerate(_v)
       if len(morae(_w)) != sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))]
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
assert not any("ぜんせん" in w for v in LYR.values() for w in v)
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
        elif mode == "fan" and L <= 0.5: mk = mk                 # ファンファーレ: 短い音もそのまま（切ると「プチッ」が出た v3）
        elif mode == "soft" and not on: mk = mk or ","
        out.append(f"{n}:{L:g}{mk}"); pos += L; first = False
    return " ".join(out)
MODE = {"verse": "soft", "pre": "soft", "chorus": "chorus", "intro": "fan", "solo": "fan", "bridge": "soft", "outro": "soft"}

# ================= 楽器 =================
LEAD = S.track("主役（トランスのリード）", "lead", patch="kfbTranceLead", volume=0.12, pan=0.0, reverb=0.28,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 4800, "q": 0.5}, {"type": "eq", "low": -3, "mid": -0.5, "midHz": 1600, "high": -2.5},
                   {"type": "plate", "mix": 0.26, "size": 1.4, "tone": -0.1}, {"type": "widen", "mix": 0.3}])
HOOF = S.track("蹄（ぱかぱか）", "keys", patch="surgeWoody", volume=0.07, pan=-0.12, reverb=0.18,
               fx=[{"type": "filter", "kind": "highpass", "freq": 380, "q": 0.6}, {"type": "plate", "mix": 0.15, "size": 1.0, "tone": -0.2}])
KL = S.track("鍵盤（左手）", "keys", patch="kfbAnalogKeys", volume=0.05, pan=-0.05, reverb=0.22)
KR = [S.track(f"鍵盤（右手）{i + 1}", "keys", patch="kfbAnalogKeys", volume=0.04, pan=0.1, reverb=0.24) for i in range(3)]
PAD = [S.track(f"うしろの広がり{i + 1}", "pad", patch="surgePadBright", volume=0.01, pan=(-0.3, 0.3, 0.0)[i], reverb=0.4,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 4400, "q": 0.6}]) for i in range(3)]
BASS = S.track("指弾きのベース", "bass", **{**rock_bass_spec(0.2), "ampDrive": 0.08})
CSP = lambda v, pn, sus: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "reverb": 0.2, "humanPitch": 0, "sustain": sus, "release": 0.4,
                          "fx": [{"type": "filter", "kind": "highpass", "freq": 130, "q": 0.7}]}
GL = [S.track(f"Lギター（クリーンのかき鳴らし）{i + 1}弦め", "guitar", **CSP(0.06, -0.6, 1.0)) for i in range(6)]
GR = [S.track(f"Rギター（クリーン）{i + 1}弦め", "guitar", **CSP(0.056, 0.6, 2.0)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 1991), G2.Strummer(GR, S, 1992)
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.026, pan=0, reverb=0.3)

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
    c = simple(S.chords[b]); TRI[0] = G2.triad(c, TRI[0], top_lo=66, top_hi=76, groups=((2, 3, 4), (3, 4, 5)))
    fe = 16 if pl in ST_C else 8                               # サビ・フック・ソロは 16分で振る（2ステップの裏）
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
def kl(b, kind):                                                # 鍵盤の左手
    r = bnote(b, 45); f = r + 7
    KL.bar(b, {"long": f"{N(r)}:4", "half": f"{N(r)}:2 {N(f)}:2", "push": f"{N(r)}:1.5 {N(f)}:1 {N(r + 12)}:1.5"}[kind])
GALLOP = {"walk": "E6:0.25, C6:0.25, R:1.5 E6:0.25, C6:0.25, R:1.5",                          # 並足（ぱか・ぱか）
          "run": "E6:0.25, C6:0.25, G5:0.5, E6:0.25, C6:0.25, G5:0.5, E6:0.25, C6:0.25, G5:0.5, E6:0.25, C6:0.25, G5:0.5,",   # 駆け足（ぱかぱ・ぱかぱ）
          "one": "E6:0.25, C6:0.25, G5:0.5, R:3"}
def hoof(b, kind): HOOF.bar(b, GALLOP[kind])

ST_A = ("D-----u-D-------", "D---D-u-----D-u-")                # A: すき間の多いかき鳴らし（はねる16分の上で）
ST_B = ("D---D---D---D-u-", "D-u-D---D-u-D---")
ST_C = ("D--uD-D-D--uD-D-", "D-D-D--uD-D-D--u", "D--uD-D---DuD-D-", "D-D-D--uD-D-D-Du")     # サビ: 2ステップに合わせて裏を足す
BA = (("x-----x-x-------", "0 4 2"), ("x-------x---x---", "0 4 7"))
BB = (("x---x---x---x---", "0 0 2 4"), ("x---x---x---x-x-", "0 0 4 4 2"))
BCH = (("x-xxx-xxx-xxx-x-", "0 0 0 4 4 4 2 2 2 7 4"), ("x-xxx-xxx-xxx---", "0 0 0 7 7 7 4 4 4 2"),          # サビ: 駆け足（タ・タタ）
       ("x-xxx-x-x-xxx-x-", "0 0 0 4 2 0 0 0 4 a"), ("x-xxx-xxx-x-x-x-", "0 0 0 4 4 4 2 4 7 a"))
LIB = Library(seed=1991); TR = _rnd.Random(1991)
TW = [dict(k="X.....X...X.....", s="....X.......X...", h="x.xXx.xXx.xXx.xO"), dict(k="X..X......X.....", s="....X..o....X...", h="x.xXx.xXx.xXx.xX"),
      dict(k="X.....X..X......", s="....X.......X..o", h="x.xXx.xXx.xXx.xO"), dict(k="X.........X..X..", s="....X..o.o..X...", h="x.xXx.xXx.xXxOxX")]
BO = [dict(k="X.....X..X......", s="....X..o....X..o", h="XoxoXoxoXoxoXoxO"), dict(k="X..X......X.....", s="....X.......X.o.", h="XoxoXoxoXoxoXoxo")]
GR_ = {"a0": [dict(k="X.........X.....", s=NO, h="..x...x...x...x."), dict(k="X..X......X.....", s="............o...", h="..x...x...x...x.")],
       "a": BO, "cho": TW,
       "pre": [dict(k="X.......X.x.....", s="....X.......X...", h=NO, c="r.r.r.r.r.r.r.r."), dict(k="X.......X.x...x.", s="....X.......X.oo", h=NO, c="r.r.r.r.r.r.r.r.")],
       "big": [dict(k=t["k"], s=t["s"], h="O" + t["h"][1:8] + "O" + t["h"][9:]) for t in TW],
       "bridge": [dict(k="X.........X.....", s="........X.......", h="x...x...x...x..."), dict(k="X.........X..x..", s="........X......o", h="x...x...x...x...")],
       "still": [dict(k=NO, s=NO, h=NO, t=NO, c=NO)] * 2}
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
    g = GR_[kind][i % len(GR_[kind])]; bar = {"k": g["k"], "s": g["s"], "h": g["h"], "t": g.get("t", NO), "c": g.get("c", NO)}
    if fill == "lin4": put_lin(bar, TR.choice(LIN4))
    elif fill == "lin8": put_lin(bar, TR.choice(LIN8))
    elif fill == "gmd":
        f = LIB.gmd_fill_bar(bpm=136, energy=(0.5, 0.95))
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
    if VOCAL and n in LYR:                                 # 歌う所: 主役のシンセは鳴らさない（歌をなぞるリードはなし）
        V.bar(b, ln); LY.bar(b, ln, LYR[n][i])
    elif ln != "R:4":
        LEAD.bar(b, phrase(ln, MODE[kd]))
    if n == "出走前":                                       # はじめ4小節: 蹄（並足）とパッドの上で、シンセブラスが大サビの旋律を吹く → 全員
        if i < 4:
            hoof(b, "walk"); held(PAD, b, 64, "?:4"); kl(b, "long"); held(KR, b, 64, "?:4")     # 2026-12-12 前奏の最初が小さすぎた（-8.8dB）→ 鍵盤の和音とベースで支える
            if i >= 2: BASS.bar(b, f"{N(bnote(b))}:4")
            if i == 3: RIS.bar(b, "C4:4"); put_bar(D, b, dict(k=NO, s="........o.o.oOOO", h=NO, t=NO, c=NO))
        else:
            strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); bline(b, *BCH[i % 4]); drum(b, "cho", fill=fill_at(i, L), crash_=i in (4, 8), i=i)
            held(KR, b, 67, "R:0.5 ?:1, R:0.5 ?:2,"); kl(b, "push"); held(PAD, b, 64, "?:4")
            if i in (4, 8): hoof(b, "one")
    elif n == "A1":                                         # 前半はギター1本と蹄とキック。後半でRギターと鍵盤が入る
        if i < 8:
            SL.bar(b, ST_A[i % 2], sh_open(b)); bline(b, *BA[i % 2]); drum(b, "a0", fill="lin4" if i == 7 else None, i=i)
            if i % 4 == 0: hoof(b, "walk")
            if i >= 4: kl(b, "long")
        else:
            SL.bar(b, ST_A[i % 2], lo_of(b)); SR.arp(b, ("0-2-4---3-1---2-", "0---3-4-2---1-3-")[i % 2], sh_open(b)); bline(b, *BA[i % 2])
            drum(b, "a", fill=fill_at(i, L) if i % 4 == 3 else None, crash_=i == 8, i=i); kl(b, "half"); held(KR, b, 64, "R:1 ?:1, R:1 ?:1,")
    elif kd == "pre" and n != "立ち上げ":                    # B: ライドで上がっていく
        strum(b, ST_B[i % 2], ST_B[(i + 1) % 2]); drum(b, "pre", fill=fill_at(i, L), crash_=i == 0, i=i); bline(b, *BB[i % 2])
        kl(b, "half"); held(KR, b, 64 + i // 3, "?:2, ?:2,"); held(PAD, b, 62, "?:4")
        if i == L - 2: RIS.bar(b, "D4:8")
        if n == "B2" and i < 4: drum(b, "a", i=i)            # 売り切れのあと: 前半は少し静かに
        if n == "B1" and last:                              # サビ1の前: 「ね」のあと3拍めで全員止まって、間をあけてから入る
            SL.bar(b, "D---D-u-........", sh_open(b)); SR.bar(b, "D---D-u-........", TRI[0] or sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:1.5 R:2.5")
            put_bar(D, b, dict(k="X.......X.......", s="....X...........", h=NO, t=NO, c="r.r.r..........."))
    elif n in ("サビ1", "サビ2", "大サビ"):
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); bline(b, *BCH[i % 4])
        drum(b, "big" if n == "大サビ" else "cho", fill=fill_at(i, L) if not (n == "大サビ" and last) else None, crash_=i % 4 == 0, i=i)
        kl(b, "push"); held(KR, b, 67, "R:0.5 ?:1, R:0.5 ?:2,"); held(PAD, b, 64, "?:4")
        if i in (0, 8): hoof(b, "one")
        if n == "大サビ" and last:                           # 「駆けてゆけ」: 歌の最後の音で終わる（全員1打してのばし、後奏なし）
            SL.bar(b, "D---------------", sh_open(b)); SR.bar(b, "D---------------", sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:4")
            put_bar(D, b, dict(k="X...............", s="X...............", h=NO, t=NO, c="C..............."))
            held(KR, b, 67, "?:7"); KL.bar(b, f"{N(bnote(b, 45))}:7"); held(PAD, b, 64, "?:7")     # 余韻の1小節で自然に消える（ぷつっと切らない）
    elif n == "フック":                                      # シンセブラスとギターの掛け合い（主役が休む所でギターが答える）
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); bline(b, *BCH[i % 4]); drum(b, "cho", fill=fill_at(i, L), crash_=i == 0, i=i)
        kl(b, "push"); held(PAD, b, 64, "?:4")
    elif n == "止まる":                                       # 全員で1打 → 蹄だけ（駆け足）
        if i == 0:                                         # 1打は鳴らしたまま余韻を残す（ぷつっと切らない）
            SL.bar(b, "D---------------", sh_open(b)); SR.bar(b, "D---------------", sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:1 R:3")
            held(PAD, b, 64, "?:6"); held(KR, b, 64, "?:4")
            put_bar(D, b, dict(k="X...............", s="X...............", h=NO, t=NO, c="C..............."))
        else:
            hoof(b, "run")
    elif n == "ソロ":                                        # シンセブラスのソロ
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); bline(b, *BCH[i % 4]); drum(b, "cho", fill=fill_at(i, L), crash_=i in (0, 8), i=i)
        kl(b, "push"); held(PAD, b, 64, "?:4")
        if i in (0, 4): hoof(b, "one")
    elif n == "Cメロ":                                       # ベースと鍵盤だけ（後半からドラム）。♭Ⅶ（G）で影
        held(KR, b, 64, "?:2, R:1 ?:1,"); kl(b, "long"); held(PAD, b, 64, "?:4")
        BASS.bar(b, f"{N(bnote(b))}:3 {N(bnote(b) + 7)}:1")
        if i >= 4: drum(b, "bridge", fill="lin8" if last else None, crash_=i == 4, i=i)
        if last: RIS.bar(b, "C4:4")
    elif n == "ゲート前":                                     # 蹄（並足）と鍵盤だけ
        hoof(b, "walk"); kl(b, "long"); held(KR, b, 62, "?:4")
    elif n == "落ちサビ":                                     # 歌と鍵盤とパッド
        held(KR, b, 64, "?:2, ?:2,"); kl(b, "long"); held(PAD, b, 64, "?:4"); drum(b, "still", i=i)
        if last: put_bar(D, b, dict(k="X...............", s="........o.o.oOOO", h=NO, t=NO, c=NO))
    elif n == "立ち上げ":                                     # ゲートが開く: 蹄がだんだん速く、上がっていく音
        kl(b, "half"); held(PAD, b, 64, "?:4"); BASS.bar(b, " ".join([f"{N(bnote(b))}:0.5"] * 8))
        hoof(b, "walk" if i < 2 else "run")
        put_bar(D, b, dict(k="X...X...X...X...", s=("........", "....X...", "X...X...", "X.X.X.X.")[i] + ("........" if i < 2 else "X.X.XxXx"), h=NO, t=NO, c=NO))
        if i == 0: RIS.bar(b, "D4:16")
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.desc = ("仮: 眠れない辞書のシンプルさを見本に、136 で書いた歌もののポップロック。イ長調・2ステップと駆け足のベース。コンセプト「即売会の杏仁亭のサクラさん」。"
          "この曲だけの音「蹄のぱかぱか」。主役はファンファーレ風のシンセブラスで、前奏で最後のサビの旋律を先に吹く。"
          "サビは ♭Ⅲ（C）と ⅳm（Dm6）で色を変える。Cメロは ♭Ⅶ（G）の影。最後は歌の最後の音で後奏なしに終わる。自作")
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
FG = {"出走前": 3.0, "A1": 2.6, "B1": 1.6, "サビ1": 1.8, "フック": 1.5, "止まる": 2.0, "B2": 1.7, "サビ2": 1.9, "ソロ": 1.6, "Cメロ": 2.0,
      "ゲート前": 2.4, "落ちサビ": 2.0, "立ち上げ": 1.8, "大サビ": 2.1, "余韻": 2.1}
FG.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("FG", "").split(",") if "=" in x)})
final_gain(path, FG)
scene_gain(path, S, {"A1": 0.85, "サビ1": 1.1, "サビ2": 1.13, "Cメロ": 0.9, "落ちサビ": 0.85, "大サビ": 1.22}, only=lambda p: "主役" not in p["role"])
js = load(path); drum_center(js); js["human"] = 0.35; js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.15
MIXDB = {"指弾き": -5.0, "鍵盤": 3.6, "ギター": 2.2, "主役": 7.6, "蹄": 6.6, "うしろの広がり": -1.3, "上がっていく": -0.4}     # ミックスダウン（v2 のステムで測った）: 主役が伴奏より小さい・蹄が -40dB で聞こえない・ベース−ドラム +0.2 → 主役 +3・蹄 +6・ベース −1（v3 で測り直し: 和音・旋律の楽器 −0.4）
if VOCAL:
    for _k in ("ギター", "鍵盤", "うしろの広がり"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
save(path, js)
if VOCAL:                                                                          # 調声（この曲用）: クリアの声で、まっすぐ前へ
    from vt3x_lib import backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        if k == "verse":                                     # A: 話すように。裏の短い音は弱く、句のおしまいは下ろす
            if x["pos"] % 1 and L_ <= 0.5: mk += "?"
            if x["tail"] and L_ >= 1: mk += "\\"
        elif k == "pre":                                     # B: 連打は軽く、跳ぶ所をしゃくる
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 3: mk += "/"
        elif k == "chorus":                                  # サビ: 跳び下りの頭を強く。のばしはゆらす
            if x["head"]: mk += "!"
            elif up and x["midi"] >= x["prev"] + 5: mk += "/"
            elif L_ <= 0.5 and x["pos"] % 1: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
        elif k == "bridge":                                  # Cメロ・落ちサビ: 静かに。短い音は弱く、のばしだけゆらす
            if L_ <= 0.6: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 7, "pre": 10, "chorus": 15, "bridge": 11, "outro": 10, "intro": 10, "solo": 8},
                 scoop=0.1, slash=0.3, vib_min_beats=1.5, vib_start=0.45, auto=0.55, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.12, "pre": 0.02, "chorus": 0.12, "bridge": -0.18}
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
