# U16-08「らむさんは数えられない」（仮）— 2026-12-12 人間「眠れない辞書みたいな曲を作りましょう。コンセプトは羊のらむさん」（BGM と歌入りの両方）
# 眠れない辞書のシンプルさ（主役のシンセ・左右のクリーンギター・指弾きのベース・Naked Drums・目立たない鍵盤）を見本に、112 で書いた新しい曲。
# 物語: 眠れない夜に羊を数える。いち・に・さん…と柵をとぶのに、5ひきめの「らむさん」だけは柵の前に座りこんでとばない。
#   数えなおしても、またとおせんぼ。そのうち数えるのをやめて、らむさんの背中に乗って夢の丘を朝まで歩く。
# この曲だけの音: 羊の首の鈴。羊が1ぴきとぶたびに、低い音から高い音へ「ころん」とはねる。らむさんの所で止まり、後奏ではゆっくり数えながら消える。
# 形: てくてく前奏（ベースだけ → 鈴とキック → 全員でフック）→ A1 → B1 → サビ1 → 間奏 → B2（2番は A を飛ばす）→ サビ2 → Cメロ（E♭→F→G）→ 落ちサビ → 大サビ → 後奏（フェードアウト）
# これまでの曲と変えたところ: ベースだけで始まる・2番の A を飛ばす・フェードアウトで終わる・8分を少しはねるスキップ・ト長調 112・鍵盤はエレピ
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
VOCAL = _os.environ.get("VB_VOCAL") == "1"
SWING = 0.35                                                   # 8分の裏を swing/6 拍おくらせる（スキップの足どり）。歌は vswing で同じだけずらす

S = Song("99", "u16-08-ramu", "らむさんは数えられない（仮）", "Ramu-san Can't Be Counted", 112, 4, "G", "major", "歌もののポップロック（112・スキップ・眠れない辞書の形を見本に）")
S.kit = "naked"; S.flags = "--bass finger " + S.flags + " --space room --space-wet 0.12"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.36

HKC = ["Gmaj9", "D/F#", "Em9", "Cmaj7", "Am9", "Bm7", "Cmaj7", "D7sus4"]
AC = ["G", "G/B", "C", "Cm6", "G/B", "Bbdim7", "Am7", "D7", "Em7", "Em7/D", "Cmaj7", "B7", "Am7", "D/C", "Bm7", "E7"]
BCH = ["Cmaj7", "Bm7", "Am7", "D/F#", "Cmaj7", "B7/D#", "Em7", "D7sus4"]
CHO = ["Cmaj7", "Bm7", "Em9", "Ebmaj7", "Am9", "D7", "Gmaj9", "E7", "Cmaj7", "Bm7", "Em9", "Ebmaj7", "Am9", "Cm6", "Gmaj9/D", "D7sus4"]
CH = {"てくてく前奏": HKC, "A1": AC, "B1": BCH, "サビ1": CHO, "間奏": HKC, "B2": BCH, "サビ2": CHO,
      "Cメロ": ["Ebmaj7", "F6", "Gmaj7", "Gmaj7", "Ebmaj7", "F6", "Am7", "D7sus4"], "落ちサビ": CHO[:8],
      "大サビ": CHO[:14] + ["Gmaj9/D", "G"], "後奏": HKC[:6] + ["Cmaj7", "Gmaj9"]}
KIND = {"てくてく前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "B2": "pre", "サビ2": "chorus",
        "Cメロ": "bridge", "落ちサビ": "bridge", "大サビ": "chorus", "後奏": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {7, 9, 11, 0, 2, 4, 6}

# ================= 旋律（歌の高さで書く）=================
HOOK = ["D5:0.5 R:0.5 B4:0.5 G5:1 F#5:0.5 D5:1", "A4:0.5 R:0.5 F#4:0.5 D5:1 E5:0.5 F#5:1", "G5:0.5 R:0.5 E5:0.5 B5:1 A5:0.5 F#5:1", "E5:1.5 D5:0.5 B4:2",
        "C5:0.5 R:0.5 A4:0.5 E5:1 D5:0.5 C5:1", "D5:0.5 R:0.5 B4:0.5 F#5:1 E5:0.5 D5:1", "E5:0.5 G5:0.5 E5:0.5 D5:0.5 C5:0.5 B4:0.5 G4:1", "A4:2 R:2"]
M_A1 = ["R:0.5 D4:0.5 G4:0.5 G4:0.5 A4:0.5 B4:0.5 A4:0.5 G4:0.5", "B4:1 A4:0.5 G4:0.5 D4:1 R:1",
        "R:0.5 E4:0.5 G4:0.5 C5:0.5 B4:0.5 G4:0.5 E4:0.5 G4:0.5", "A4:1.5 G4:0.5 Eb4:1 R:1",
        "R:0.5 D4:0.5 G4:0.5 B4:0.5 D5:1 B4:1", "Db5:0.5 Bb4:0.5 G4:0.5 E4:0.5 G4:0.5 Bb4:0.5 R:1",
        "R:0.5 C5:0.5 C5:0.5 B4:0.5 A4:0.5 G4:0.5 E4:0.5 G4:0.5", "A4:1.5 F#4:0.5 R:2",
        "R:0.5 B3:0.5 E4:0.5 G4:0.5 B4:1 A4:1", "G4:1 F#4:1 E4:1 R:1",
        "R:0.5 E4:0.5 G4:0.5 B4:0.5 E5:1 D5:1", "D#5:1.5 B4:0.5 F#4:1 R:1",
        "R:0.5 A4:0.5 C5:0.5 E5:0.5 D5:0.5 C5:0.5 A4:1", "F#4:0.5 A4:0.5 D5:0.5 C5:0.5 A4:0.5 F#4:0.5 R:1",
        "R:0.5 D5:0.5 B4:0.5 A4:0.5 F#4:1 A4:1", "G#4:1.5 B4:0.5 D5:1 R:1"]
M_B1 = ["R:0.5 G4:0.5 G4:0.5 E4:0.5 G4:0.5 B4:0.5 C5:0.5 B4:0.5", "D5:1 B4:0.5 A4:0.5 F#4:1 D4:1",
        "R:0.5 A4:0.5 A4:0.5 C5:0.5 E5:0.5 D5:0.5 C5:0.5 A4:0.5", "D5:1 C5:0.5 A4:0.5 F#4:0.5 A4:0.5 R:1",
        "G4:0.5 G4:0.5 B4:0.5 C5:0.5 E5:0.5 D5:0.5 C5:0.5 B4:0.5", "D#5:1 C5:0.5 B4:0.5 A4:0.5 F#4:0.5 R:1",
        "R:0.5 E4:0.5 G4:0.5 B4:0.5 E5:1 D5:1", "D5:1 C5:1 R:2"]
M_B2 = list(M_B1); M_B2[4] = "R:0.5 G4:0.5 B4:0.5 C5:0.5 E5:0.5 D5:0.5 C5:0.5 B4:0.5"; M_B2[5] = "D#5:1 C5:0.5 B4:0.5 A4:0.5 F#4:0.5 B4:1"
M_B2[6] = "R:0.5 E4:0.5 G4:0.5 B4:0.5 E5:1 D5:0.5 B4:0.5"; M_B2[7] = "D5:0.5 B4:1.5 R:2"
M_C1 = ["B4:0.5 E5:0.5 D5:1 B4:1 R:1", "R:0.5 D5:0.5 D5:0.5 C5:0.5 B4:0.5 A4:1.5",
        "R:0.5 G4:0.5 B4:0.5 D5:0.5 F#5:1 E5:0.5 D5:0.5", "D5:1.5 Bb4:0.5 G4:1 R:1",
        "R:0.5 A4:0.5 C5:0.5 E5:0.5 E5:1.5 D5:0.5", "C5:0.5 C5:0.5 D5:0.5 C5:0.5 A4:0.5 F#4:0.5 A4:1",
        "R:0.5 B4:0.5 D5:0.5 F#5:0.5 E5:0.5 D5:0.5 B4:1", "G#4:2 B4:1 R:1",
        "B4:0.5 E5:0.5 D5:0.5 B4:0.5 C5:0.5 D5:0.5 R:1", "R:0.5 D5:0.5 B4:0.5 A4:0.5 F#4:2",
        "R:0.5 G4:0.5 B4:0.5 E5:0.5 D5:0.5 B4:0.5 D5:1", "Eb5:2 D5:1 R:1",
        "R:0.5 C5:0.5 C5:0.5 B4:0.5 A4:0.5 E5:1.5", "Eb5:1 D5:0.5 C5:0.5 A4:1 R:1",
        "R:1 B4:0.5 A4:0.5 B4:1 D5:1", "C5:1 B4:0.5 A4:0.5 G4:1 R:1"]
M_C2 = list(M_C1); M_C2[2] = "R:0.5 G4:0.5 B4:0.5 D5:0.5 F#5:1 E5:1"; M_C2[5] = "C5:0.5 C5:0.5 D5:0.5 C5:0.5 A4:0.5 F#4:0.5 A4:0.5 C5:0.5"
M_C2[9] = "R:0.5 D5:0.5 B4:0.5 A4:0.5 F#4:0.5 A4:0.5 B4:1"; M_C2[10] = "R:0.5 G4:0.5 B4:0.5 E5:0.5 D5:1 B4:1"
M_BIG = list(M_C1); M_BIG[15] = "A4:1 B4:1 G4:2"
M_OC = [M_C1[0], M_C1[1], "R:0.5 G4:0.5 B4:0.5 D5:0.5 E5:1 D5:1", M_C1[3], M_C1[4], "C5:0.5 C5:0.5 D5:0.5 C5:0.5 A4:2", "R:0.5 B4:0.5 D5:0.5 E5:0.5 D5:1 B4:1", M_C1[7]]
M_CM = ["R:0.5 G4:0.5 G4:0.5 Bb4:0.5 D5:0.5 C5:0.5 Bb4:0.5 G4:0.5", "A4:1 F4:0.5 A4:0.5 C5:0.5 D5:0.5 R:1",
        "R:0.5 B4:0.5 D5:0.5 F#5:0.5 E5:1 D5:0.5 B4:0.5", "D5:1 B4:0.5 A4:0.5 G4:1 D4:0.5 R:0.5",
        "R:0.5 Bb4:0.5 Bb4:0.5 G4:0.5 Eb4:0.5 G4:0.5 Bb4:0.5 D5:0.5", "C5:1 A4:0.5 F4:0.5 A4:0.5 C5:0.5 R:1",
        "R:0.5 E5:0.5 D5:0.5 C5:0.5 B4:0.5 A4:0.5 E4:1", "G4:1 A4:1 D4:1 R:1"]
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
VO = int(_os.environ.get("VARY", "0"))                        # 歌のリズムが 普段着の手紙・楓のしおり と似た → 小節ごとにリズムの形を変える（サビのくり返しは同じ形のまま）
def skip(l, k):                                                # スキップ（付点8分＋16分）: 拍の頭からの 8分2つを 0.75＋0.25 にする。小節ごとに、どの拍を跳ねるかを変える
    t = [[x.split(":")[0], float(x.split(":")[1])] for x in l.split()]; pos = 0.0; out = []; j = 0
    beats = ((0, 2), (1, 3), (0, 1, 2, 3), (2,), (0,))[k % 5]
    while j < len(t):
        n, L = t[j]
        if j + 1 < len(t) and n != "R" and t[j + 1][0] != "R" and L == 0.5 and t[j + 1][1] == 0.5 and abs(pos - round(pos)) < 1e-6 and int(round(pos)) in beats:
            out += [[n, 0.75], [t[j + 1][0], 0.25]]; pos += 1; j += 2; continue
        out.append([n, L]); pos += L; j += 1
    return " ".join(f"{n}:{d:g}" for n, d in out)
def VV(ls, o): return [skip(vary(l, i + o + VO), i + o + VO) for i, l in enumerate(ls)]
M_A1 = VV(M_A1, 0); M_B1 = VV(M_B1, 1); M_B2 = VV(M_B2, 1); M_C1 = VV(M_C1, 2); M_C2 = VV(M_C2, 2); M_BIG = VV(M_BIG, 2); M_OC = VV(M_OC, 2); M_CM = VV(M_CM, 0)
MEL = {"てくてく前奏": ["R:4"] * 4 + HOOK[4:], "A1": M_A1, "B1": M_B1, "サビ1": M_C1, "間奏": HOOK, "B2": M_B2, "サビ2": M_C2,
       "Cメロ": M_CM, "落ちサビ": M_OC, "大サビ": M_BIG, "後奏": HOOK[:6] + ["E5:0.5 G5:0.5 E5:0.5 D5:0.5 B4:2", "D5:4"]}
for _k, _v in MEL.items():
    assert len(_v) == len(CH[_k]), (_k, len(_v))
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1]) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)
def vswing(l):                                                 # 歌: 8分の裏で始まる音を swing/6 拍おくらせる（伴奏のはねとそろえる）
    t = [[x.split(":")[0], float(x.split(":")[1])] for x in l.split()]; d = SWING / 6
    st = [sum(x[1] for x in t[:j]) for j in range(len(t))]
    for j in range(1, len(t)):
        if abs(st[j] % 1 - 0.5) < 1e-6 and t[j][1] > d * 2 and t[j - 1][1] > d:
            t[j - 1][1] += d; t[j][1] -= d
    return " ".join(f"{n}:{round(v, 4):g}" for n, v in t)

# 歌詞（1小節の音の数＝かなの数。「っ」「ー」なし・曲名の言葉なし）
LYR = {"A1": ["ねむれないよる", "まくらを", "だいてかぞえる", "ひつじ", "いちにさん", "さくをこえて", "ふわりととんだ", "よん",
              "ごひきめで", "とまる", "もこもこの", "あのこ", "さくのまえで", "すわりこんで", "こちらみて", "わらう"],
       "B1": ["なまえはなあに", "らむさんと", "こたえるみたい", "めをとじて", "かぞえなおしても", "またそこで", "とおせんぼ", "ねえ"],
       "サビ1": ["らむさん", "とばないの", "ゆめのさくの", "まえで", "ふかふかの", "せなかにのせて", "つれていくよ", "ほら",
               "かぞえなくて", "いいよる", "ほしのはらを", "ゆく", "らむさんと", "ふたりで", "あさまで", "あるこう"],
       "B2": ["きのうもきみは", "そこにいて", "けいとのような", "くもをはむ", "かぞえるよりも", "となりがいい", "しらないふり", "めえ"],
       "サビ2": ["らむさん", "とばないで", "そのままで", "いいよ", "ふわふわの", "しろいくもにのり", "そらをゆくよ", "ほら",
               "ねむるまえの", "ないしょばなし", "きみにだけ", "いう", "らむさんと", "ふたりで", "あさまで", "あるこう"],
       "Cメロ": ["かぞえきれない", "ほしのかず", "かぞえなくて", "いいんだね", "まぶたのうらに", "ひろがるの", "みどりのおか", "ゆこう"],
       "落ちサビ": ["らむさん", "ありがとう", "ねむれない", "よるに", "きみがいて", "くれたから", "こわくない", "もう"],
       "大サビ": ["らむさん", "とばないの", "ゆめのさくの", "まえで", "ふかふかの", "せなかにのせて", "つれていくよ", "ほら",
               "かぞえなくて", "いいよる", "ほしのはらを", "ゆく", "らむさんと", "ふたりで", "おやすみ", "なさい"]}
BAD = [(_k, _j, _w, len(morae(_w)), sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))) for _k, _v in LYR.items() for _j, _w in enumerate(_v)
       if len(morae(_w)) != sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))]
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
assert not any("かぞえられない" in w for v in LYR.values() for w in v)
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
        elif mode == "hop" and L <= 0.5: mk = mk or ","          # フック: 短い音ははずむように切る
        out.append(f"{n}:{L:g}{mk}"); pos += L; first = False
    return " ".join(out)
MODE = {"verse": "verse", "pre": "pre", "chorus": "chorus", "intro": "hop", "solo": "hop", "bridge": "soft", "outro": "hop"}

# ================= 楽器 =================
LEAD = S.track("主役（やわらかい矩形波）", "lead", patch="kfbOdinSquareLead", volume=0.13, pan=0.0, reverb=0.3,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 3600, "q": 0.5}, {"type": "eq", "low": -2, "mid": -1.0, "midHz": 1800, "high": -3},
                   {"type": "plate", "mix": 0.3, "size": 1.5, "tone": -0.15}, {"type": "widen", "mix": 0.3}])
BELLJ = S.track("羊の鈴（ころん）", "keys", patch="kfbDigiMallet", volume=0.06, pan=0.15, reverb=0.32,
                fx=[{"type": "plate", "mix": 0.3, "size": 1.5, "tone": -0.2}, {"type": "widen", "mix": 0.35}])
PL = S.track("エレピ（左手）", "keys", patch="kfbDxTineEp", volume=0.05, pan=-0.05, reverb=0.24)
EP = [S.track(f"エレピ（右手）{i + 1}", "keys", patch="kfbDxTineEp", volume=0.04, pan=0.08, reverb=0.26) for i in range(3)]
PAD = [S.track(f"うしろの広がり{i + 1}", "pad", patch="surgePadVerbPad", volume=0.01, pan=(-0.3, 0.3, 0.0)[i], reverb=0.4,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 4200, "q": 0.6}]) for i in range(3)]
BASS = S.track("指弾きのベース", "bass", **{**rock_bass_spec(0.2), "ampDrive": 0.08})
CSP = lambda v, pn, sus: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "reverb": 0.2, "humanPitch": 0, "sustain": sus, "release": 0.4,
                          "fx": [{"type": "filter", "kind": "highpass", "freq": 130, "q": 0.7}]}
GL = [S.track(f"Lギター（クリーンのかき鳴らし）{i + 1}弦め", "guitar", **CSP(0.06, -0.6, 1.0)) for i in range(6)]
GR = [S.track(f"Rギター（クリーン）{i + 1}弦め", "guitar", **CSP(0.056, 0.6, 2.2)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 1881), G2.Strummer(GR, S, 1882)
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.026, pan=0, reverb=0.3)

def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def sh_open(b):
    c = simple(S.chords[b])
    if "dim" in S.chords[b]: c = "Bbm" if False else c
    return G2.open_shape(c) or G2.low_shape(c, with_third=True)
def lo_of(b): return G2.low_shape(simple(S.chords[b]), with_third=True)
TRI = [None]
def strum(b, pl, pr):
    c = simple(S.chords[b]); TRI[0] = G2.triad(c, TRI[0], top_lo=66, top_hi=74, groups=((2, 3, 4), (3, 4, 5)))
    SL.bar(b, pl, sh_open(b)); SR.bar(b, pr, TRI[0])
def bnote(b, lo=31):
    ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else root(ch); return lo + ((PCX[bn] - lo) % 12)
def bline(b, pat, steps, lo=31):
    ch = S.chords[b]; r = bnote(b, lo)
    cp = {x % 12 for x in voice(ch, 60, 4)}
    ok = {pc for pc in SCL if pc in cp or not any((pc - c) % 12 in (1, 11) for c in cp)} | cp | {r % 12}
    L = [m for m in range(r - 12, r + 25) if m % 12 in ok]; z = L.index(r)
    st = steps.split(); n = pat.count("x") + pat.count("X")
    seq = [L[z - 1] if x == "a" else L[z + int(x)] for x in (st * 16)[:n]]
    it = iter(seq); BASS.bar(b, grid(pat, lambda i: next(it)))
def walkb(b):                                                  # てくてく歩くベース（根音 → 3度 → 5度 → 6度 → 5度・3度。次の和音へは近い音から）
    ch = S.chords[b]; r = bnote(b, 31); pcs = sorted({v % 12 for v in voice(ch, 60, 4)})
    ts = [m for m in range(r, r + 14) if m % 12 in pcs or m % 12 in SCL and m - r in (9,)]
    t1 = ts[min(1, len(ts) - 1)]; t2 = ts[min(2, len(ts) - 1)]; t3 = ts[min(3, len(ts) - 1)]
    BASS.bar(b, f"{N(r)}:1 {N(t1)}:0.5 {N(t2)}:0.5 {N(t3)}:1 {N(t2)}:0.5 {N(t1)}:0.5")
def lh(b, kind):                                               # エレピの左手
    r = bnote(b, 43); f = r + 7
    PL.bar(b, {"long": f"{N(r)}:4", "half": f"{N(r)}:2 {N(f)}:2", "hop": f"{N(r)}:1.5 {N(f)}:0.5, {N(r + 12)}:1 {N(f)}:1,"}[kind])
def jump(b, beats=(0,)):                                       # 羊の鈴: 1ぴきとぶたびに、低い音から高い音へ「ころん」とはねる
    pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; ts = [m for m in range(74, 100) if m % 12 in pcs]
    lo = ts[0]; hi = next((m for m in ts if m >= lo + 8), ts[-1])
    out = []; pos = 0.0
    for bt in sorted(beats):
        if bt > pos: out.append(f"R:{bt - pos:g}")
        out += [f"{N(lo)}:0.25,", f"{N(hi)}:0.75,"]; pos = bt + 1
    if pos < 4: out.append(f"R:{4 - pos:g}")
    BELLJ.bar(b, " ".join(out))

ARP_R = ("0-2-4---3-1---2-", "0---3-4-2---1-3-")
ST_A = ("D-----u-D-------", "D---D-u-----D-u-")              # A: すき間の多いかき鳴らし
ST_B = ("D---D-u-D---D-u-", "D-u-D-u-D---D-u-")
ST_C = ("D---D-u---u-D-u-", "D-u---u-D-u-D-u-", "D---D-u-D-u-D-u-", "D-u-D---D-u-D-U-")
BA = (("x-----x-x-------", "0 4 2"), ("x-------x---x---", "0 4 7"))
BB = (("x---x---x---x-x-", "0 0 4 4 2"), ("x---x---x---x---", "0 2 4 a"))
BC = (("x-----x-x---x---", "0 0 4 2"), ("x-----x-x-----x-", "0 7 4 a"), ("x---x-x---x-----", "0 0 7 4"), ("x-----x-x---x-x-", "0 0 4 2 a"))
LIB = Library(seed=1881); TR = _rnd.Random(1881)
GR_ = {"a0": [dict(k="X.......X.......", s=NO, h="..x...x...x...x."), dict(k="X.......X.....x.", s="............o...", h="..x...x...x...x.")],    # A1 前半: 裏のハイハットだけ（てくてく）
       "a": [dict(k="X.....x.X.......", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.....x.X.....x.", s="....X..o....X...", h="x.x.x.x.x.x.x.x.")],
       "pre": [dict(k="X.......X.x.....", s="....X.......X...", h=NO, c="r.r.r.r.r.r.r.r."), dict(k="X.......X.x...x.", s="....X.......X.oo", h=NO, c="r.r.r.r.r.r.r.r.")],  # B: ライド
       "cho": [dict(k="X.....x.X.x.....", s="....X.......X...", h="x.x.x.x.x.x.x.O."), dict(k="X.....x.X.x...x.", s="....X..o....X...", h="x.x.O.x.x.x.x.x.")],
       "half": [dict(k="X.........X.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="X.........X..x..", s="........X......o", h="x.x.x.x.x.x.x.x.")],  # Cメロ: 半分の速さ
       "big": [dict(k="X.....x.X.x.....", s="....X.......X...", h="O.x.x.x.O.x.x.x."), dict(k="X.....x.X.x...x.", s="....X..o....X.o.", h="O.x.x.x.O.x.x.O.")],
       "still": [dict(k="X...............", s=NO, h=NO, t=NO, c=NO), dict(k=NO, s=NO, h=NO, t=NO, c=NO)]}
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
        f = LIB.gmd_fill_bar(bpm=112, energy=(0.45, 0.9))
        if f: bar.update({k: f[k] for k in "kshtc"})
        else: put_lin(bar, TR.choice(LIN8))
    if crash_: bar["c"] = "C" + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)
def fill_at(i, L):
    if i == L - 1: return TR.choice(("gmd", "lin8"))
    return "lin4" if i % 4 == 3 else None

# ================= 場面ごと =================
WALK0 = ["G2:1 B2:0.5 D3:0.5 E3:1 D3:0.5 B2:0.5", "F#2:1 A2:0.5 D3:0.5 F#3:1 E3:0.5 D3:0.5"]      # ベースだけの2小節（てくてく）
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if VOCAL and n in LYR:                                 # 歌う所: 主役のシンセは鳴らさない（歌をなぞるリードはなし）
        sw = vswing(ln); V.bar(b, sw); LY.bar(b, sw, LYR[n][i])
    elif ln != "R:4":
        LEAD.bar(b, phrase(ln, MODE[kd]))
    if n == "てくてく前奏":                                 # ベースだけ → 鈴とキックとエレピ → 全員でフック
        if i < 2: BASS.bar(b, WALK0[i])
        elif i < 4:
            walkb(b); jump(b, (0, 2)); held(EP, b, 67, "R:0.5 ?:1.5, R:0.5 ?:1.5,"); lh(b, "hop")
            put_bar(D, b, dict(k="X.......X.......", s=NO, h="..x...x...x...x.", t=NO, c=NO) if i == 2 else dict(k="X.......X.......", s="............XxXX", h="..x...x...x.....", t=NO, c=NO))
        else:
            strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); bline(b, *BC[i % 4]); drum(b, "cho", fill=fill_at(i, L), crash_=i == 4, i=i)
            held(EP, b, 67, "R:0.5 ?:1.5, R:0.5 ?:1.5,"); lh(b, "hop"); held(PAD, b, 64, "?:4"); jump(b, (0,))
    elif n == "A1":                                         # 前半はベースとキックとギター1本。鈴は「いち・に・さん」「よん」でとび、5ひきめで止まる
        if i == 9:                                          # 「とまる」: らむさんが柵の前で止まる → 全員が2拍めのあとで止まる（鈴も鳴らない）
            SL.bar(b, "D-------........", sh_open(b)); SR.bar(b, "D-------........", sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:1.75 R:2.25")
            put_bar(D, b, dict(k="X...............", s=NO, h="x.x.x...........", t=NO, c=NO)); lh(b, "half")
        elif i < 8:
            SL.bar(b, ST_A[i % 2], sh_open(b)); walkb(b) if i % 2 == 0 else bline(b, *BA[i % 2]); drum(b, "a0", fill="lin4" if i == 7 else None, i=i)
            if i == 4: jump(b, (1, 2, 3))
            if i == 6: jump(b, (2,))
            if i >= 4: lh(b, "long")
        else:
            SL.bar(b, ST_A[i % 2], lo_of(b)); SR.arp(b, ARP_R[i % 2], sh_open(b)); bline(b, *BA[i % 2])
            drum(b, "a", fill=fill_at(i, L) if i % 4 == 3 else None, crash_=i == 8, i=i); lh(b, "half"); held(EP, b, 64, "R:1 ?:1, R:1 ?:1,")
    elif n == "B2" and last:                                # サビ2の前: 3拍めで止めて、間をあけてから入る
        SL.bar(b, "D---D-u-........", sh_open(b)); SR.bar(b, "D---D-u-........", TRI[0] or sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:1.5 R:2.5")
        put_bar(D, b, dict(k="X.......X.......", s="....X...........", h=NO, t=NO, c="r.r.r...........")); lh(b, "half")
    elif kd == "pre":                                       # B: ライドで、のぼっていく
        strum(b, ST_B[i % 2], ST_B[(i + 1) % 2]); drum(b, "pre", fill=fill_at(i, L), crash_=i == 0, i=i); bline(b, *BB[i % 2])
        lh(b, "half"); held(EP, b, 64 + i // 3, "?:2, ?:2,"); held(PAD, b, 62, "?:4")
        if i == L - 2: RIS.bar(b, "D4:8")
    elif n in ("サビ1", "サビ2", "大サビ"):
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); bline(b, *BC[i % 4])
        drum(b, "big" if n == "大サビ" else "cho", fill=fill_at(i, L) if not (n == "大サビ" and last) else None, crash_=i % 4 == 0, i=i)
        lh(b, "hop"); held(EP, b, 67, "R:0.5 ?:1.5, R:0.5 ?:1.5,"); held(PAD, b, 64, "?:4")
        if i in (0, 8): jump(b, (0,))
        if n == "大サビ" and last:                           # 「おやすみなさい」: 和音を1回のばして後奏へ
            SL.bar(b, "D-------------.-", sh_open(b)); SR.bar(b, "D-------------.-", sh_open(b)); BASS.bar(b, f"{N(bnote(b))}:3.5 R:0.5")
            put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c="C..............."))
    elif n == "間奏":                                        # フック。鈴が数えなおす
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); bline(b, *BC[i % 4]); drum(b, "cho", fill=fill_at(i, L), crash_=i == 0, i=i)
        lh(b, "hop"); held(PAD, b, 64, "?:4"); jump(b, (0, 2) if i < 4 else (0,))
    elif n == "Cメロ":                                       # 夢の色（E♭→F→G）。半分の速さのノリ
        SR.arp(b, ARP_R[i % 2], sh_open(b)); lh(b, "long"); held(EP, b, 64, "?:2, R:1 ?:1,"); held(PAD, b, 64, "?:4")
        BASS.bar(b, f"{N(bnote(b))}:3 {N(bnote(b) + 7)}:1"); drum(b, "half", fill="lin8" if last else None, crash_=i == 0, i=i)
        if last: RIS.bar(b, "D4:4")
    elif n == "落ちサビ":                                     # 歌と鍵盤と鈴だけ
        held(EP, b, 64, "?:2, ?:2,"); lh(b, "long"); held(PAD, b, 64, "?:4"); drum(b, "still", i=i)
        if i % 2 == 0: jump(b, (0,))
        if last: put_bar(D, b, dict(k="X...............", s="........o.o.oOOO", h=NO, t=NO, c=NO)); RIS.bar(b, "D4:4")
    elif n == "後奏":                                        # フックを1回。鈴がゆっくり数えながら、眠るように消える
        if i < 6:
            strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); bline(b, *BC[i % 4]); drum(b, "a", fill=None, crash_=i == 0, i=i); lh(b, "hop"); held(PAD, b, 64, "?:4")
        else:
            SR.arp(b, ARP_R[i % 2], sh_open(b)); lh(b, "long"); held(PAD, b, 64, "?:4"); BASS.bar(b, f"{N(bnote(b))}:4"); drum(b, "a0", i=i)
        if i % 2 == 0: jump(b, (0,))
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.fade_out = 10.0
S.desc = ("仮: 眠れない辞書のシンプルさを見本に、112 で書いた歌もののポップロック。ト長調・8分を少しはねるスキップ。コンセプト「羊のらむさん」。"
          "この曲だけの音「羊の鈴」（羊がとぶたびに低い音から高い音へ「ころん」）。ベースだけで始まり、2番は A を飛ばして B から。"
          "サビは IV-iii-vi-♭VI で始まる。Cメロは E♭→F→G の夢の色。最後は鈴がゆっくり数えながらフェードアウト。自作")
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, final_gain, scene_gain
path = _sys.argv[1]
js = load(path)
def _vel_safe(st, js):                                         # 弦ごとの強さ。数が合わない弦（同じ音のつなぎ目で1音まとまった所）は、その弦だけ強さを付けない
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
FG = {"てくてく前奏": 3.5, "A1": 2.6, "B1": 1.6, "サビ1": 1.8, "間奏": 1.5, "B2": 1.6, "サビ2": 1.9, "Cメロ": 1.9, "落ちサビ": 2.0, "大サビ": 2.1, "後奏": 1.8}
FG.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("FG", "").split(",") if "=" in x)})
final_gain(path, FG)
scene_gain(path, S, {"A1": 0.85, "サビ1": 1.1, "サビ2": 1.13, "Cメロ": 0.9, "落ちサビ": 0.85, "大サビ": 1.22}, only=lambda p: "主役" not in p["role"])
js = load(path); drum_center(js); js["human"] = 0.3; js["guitarWobble"] = False; js["swing"] = SWING; js["swing16"] = 0.0
MIXDB = {"指弾き": -4.0, "エレピ": 5.6, "ギター": 2.6, "主役": 6.2, "羊の鈴": 1.0, "うしろの広がり": -0.9, "スネア": -0.45}   # 2026-12-12 人間「スネア0.95ぐらいでいいかも」→ ×0.95＝−0.45dB     # ミックスダウン（サビ1 32+16）で測って決めた: 主役 +1.7・ギター・エレピ・広がり −0.4
if VOCAL:
    for _k in ("ギター", "エレピ", "うしろの広がり"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))   # 長さ 0 の音・休みは消す
save(path, js)
if VOCAL:                                                                          # 調声（この曲用）: キュートの声で、話しかけるように
    from vt3x_lib import backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        if k == "verse":                                     # A: 数えるように軽く。裏の短い音は弱く、上へとぶ音は少しはずむ
            if x["pos"] % 1 and L_ <= 0.5: mk += "?"
            if up and x["midi"] >= x["prev"] + 4: mk += "/"
            if x["tail"] and L_ >= 1: mk += "\\"
        elif k == "pre":                                     # B: たずねるように。句の頭は強く、上がる線をしゃくる
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 3: mk += "/"
        elif k == "chorus":                                  # サビ: 「らむさん」の跳ねをしゃくって強く。のばしはゆらす
            if up and x["midi"] >= x["prev"] + 5: mk += "!/"
            elif x["head"]: mk += "!"
            elif L_ <= 0.5 and x["pos"] % 1: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
        elif k == "bridge":                                  # Cメロ・落ちサビ: 眠りかけの声。短い音は弱く、のばしだけゆらす
            if L_ <= 0.6: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 7, "pre": 10, "chorus": 15, "bridge": 11, "outro": 10, "intro": 10, "solo": 8},
                 scoop=0.1, slash=0.3, vib_min_beats=1.5, vib_start=0.45, auto=0.55, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.14, "pre": 0.02, "chorus": 0.12, "bridge": -0.2}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.2 if k_ in ("pre", "bridge") else 0.06)
            dyn += [[st, base[k_] + lift - 0.06], [st + 3, base[k_] + lift + 0.06], [st + 7.5, base[k_] + lift]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="cute")
    harmony(path, S, [("大サビ", 8, 16, Key("G", "major", 4))], steps=2, vol=0.26)
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
