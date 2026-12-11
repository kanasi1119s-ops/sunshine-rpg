# U16-06「ヒット・オア・スタンド」（仮）— 2026-12-11 人間「眠れない辞書みたいな曲を作りましょう。コンセプトはブラックジャック。テンポ140」（BGM と歌入りの両方）
# 眠れない辞書のシンプルさ（主役のシンセ・左右のギター・指弾きのベース・Naked Drums・目立たないピアノと広がり）を見本に、140 で書いた新しい曲。
# 物語: 恋の駆け引きをブラックジャックにたとえる。「あと1枚引く（想いを伝える）か、ここで止めるか」。21 をこえたら負け。最後は自分から1枚引いて勝負に出る。
# この曲だけの音: 「カードのピアノ」（高いピアノのオクターブを短く。カードをめくる手つき）。開幕の間・ディーラーの手番・最後の1音（エース）で鳴る。
# 形: 開幕（全員の 2＋1 のキメ → カードを1枚めくる間 → もう一度キメ → フィル → 全員でフック）→ A1 → サビ1（1番は B なし）→ 間奏 → A2 → B2 → サビ2 → ディーラーの手番（ベースとドラムとカードのピアノ）→ Cメロ（変ロ長調）→ 落ちサビ → サビ3 → 大サビ → 後奏（2＋1 のキメで止まり、ピアノの1音だけ）
# これまでの曲と変えたところ: 8分をはねる（シャッフル）・ト短調・A は歩くベース・終わりはキメで止めて1音だけ残す
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
VOCAL = _os.environ.get("VB_VOCAL") == "1"
INTRO = _os.environ.get("INTRO", "A")                         # 始まりの案（A: いまの形）
SWING = 0.6                                                    # 8分の裏を swing/6 拍おくらせる（はね）。歌は下の vswing で同じだけずらして書く

S = Song("99", "u16-06-blackjack", "ヒット・オア・スタンド（仮）", "Hit or Stand", 140, 4, "G", "minor", "歌もののポップロック（140・シャッフル・眠れない辞書の形を見本に）")
S.kit = "naked"; S.flags = "--bass finger " + S.flags + " --space room --space-wet 0.14"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.4

HK = ["Gm", "Eb", "Cm7", "D7"]
CHO = ["Gm", "F/A", "Bb", "Eb", "Cm7", "D7", "Gm", "Gm7", "Ebmaj7", "F", "Dm7", "Gm", "Cm7", "Ab", "D7sus4", "D7"]
CH = {"開幕": ["Gm", "Gm", "Eb", "D7", "Gm", "Eb", "Cm7", "D7"],                 # 2026-12-12 人間「始まり方インパクトあるやつに変えた方がいいな」→ キメで始める（はじめはシャッフルの音だけ4小節）
      "A1": ["Gm", "Gm/F", "Ebmaj7", "D7", "Cm7", "F7", "Bbmaj7", "Ebmaj7", "Cm7", "D7", "Gm", "Gm/F", "Ebmaj7", "Cm6", "D7sus4", "D7"],
      "サビ1": CHO, "間奏": HK * 2}
CH["A2"] = CH["A1"]; CH["B2"] = ["Ebmaj7", "F", "Dm7", "Gm", "Cm7", "Dm7", "Ebmaj7", "D7"]; CH["サビ2"] = CHO
CH["ディーラーの手番"] = ["Gm", "Gm", "Cm7", "Cm7", "Eb", "D7", "Gm", "D7"]
CH["Cメロ"] = ["Bbmaj7", "F/A", "Gm7", "Ebmaj7", "Bbmaj7", "F/A", "Ebmaj7", "D7sus4"]
CH["落ちサビ"] = CHO[:8]; CH["サビ3"] = CHO; CH["大サビ"] = CHO[8:]; CH["後奏"] = ["Gm", "Eb", "Cm7", "D7", "Gm", "Eb", "D7", "Gm"]
KIND = {"開幕": "intro", "A1": "verse", "サビ1": "chorus", "間奏": "solo", "A2": "verse", "B2": "pre", "サビ2": "chorus", "ディーラーの手番": "solo",
        "Cメロ": "bridge", "落ちサビ": "bridge", "サビ3": "chorus", "大サビ": "chorus", "後奏": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {7, 9, 10, 0, 2, 3, 5}

# ================= 旋律（歌の高さで書く）=================
M_A = ["R:0.5 D4:0.5 G4:0.5 Bb4:0.5 A4:1 G4:1", "F4:0.5 G4:0.5 A4:1 R:2",
       "R:0.5 G4:0.5 Bb4:0.5 G4:0.5 Eb5:1 D5:1", "C5:0.5 A4:0.5 F#4:1 R:2",
       "R:0.5 Eb4:0.5 G4:0.5 Bb4:0.5 C5:0.5 Bb4:0.5 G4:1", "A4:1 F4:0.5 Eb4:0.5 F4:1 R:1",
       "R:0.5 D5:0.5 D5:0.5 C5:0.5 Bb4:0.5 A4:0.5 Bb4:1", "G4:1.5 F4:0.5 G4:1 R:1",
       "R:0.5 C5:0.5 Eb5:0.5 D5:0.5 C5:0.5 Bb4:0.5 G4:1", "F#4:1 A4:0.5 C5:0.5 A4:1 R:1",
       "R:0.5 Bb4:0.5 D5:0.5 Bb4:0.5 A4:0.5 G4:0.5 D4:1", "F4:1 G4:1 A4:1 R:1",
       "R:0.5 G4:0.5 G4:0.5 Bb4:0.5 D5:0.5 C5:0.5 Bb4:1", "A4:1 G4:0.5 Eb4:0.5 G4:1 R:1",
       "R:0.5 G4:0.5 A4:0.5 C5:0.5 D5:2", "F#4:1 A4:1 D5:1 R:1"]
M_B = ["R:0.5 Bb4:0.5 Bb4:0.5 C5:0.5 D5:1 Bb4:1", "C5:0.5 D5:0.5 Eb5:0.5 D5:0.5 C5:1 R:1",
       "R:0.5 D5:0.5 F5:0.5 D5:0.5 C5:0.5 A4:0.5 D5:1", "D5:1.5 Bb4:0.5 G4:1 R:1",
       "R:0.5 Eb5:0.5 Eb5:0.5 D5:0.5 C5:0.5 Bb4:0.5 C5:1", "D5:1 F5:0.5 D5:0.5 C5:1 R:1",
       "R:0.5 G4:0.5 Bb4:0.5 Eb5:0.5 F5:2", "F#5:2 D5:1 R:1"]
M_C = ["R:0.5 D5:0.5 Bb4:0.5 D5:0.5 F5:1.5 D5:0.5", "C5:1 A4:0.5 C5:0.5 F5:1 R:1",
       "R:0.5 F5:0.5 F5:0.5 Eb5:0.5 D5:0.5 C5:0.5 D5:1", "Eb5:1.5 Bb4:0.5 G4:1 R:1",
       "R:0.5 G4:0.5 C5:0.5 Eb5:0.5 F5:1 Eb5:1", "D5:1 F#5:1 D5:0.5 C5:0.5 A4:1",
       "R:0.5 Bb4:0.5 D5:0.5 Bb4:0.5 G4:1 Bb4:1", "A4:1 G4:1 R:2",
       "R:0.5 G4:0.5 Bb4:0.5 D5:0.5 F5:1.5 Eb5:0.5", "D5:1 C5:0.5 A4:0.5 C5:1 F5:1",
       "R:0.5 F5:0.5 F5:0.5 D5:0.5 C5:0.5 A4:0.5 D5:1", "Bb4:1.5 A4:0.5 G4:1 R:1",
       "R:0.5 Eb5:0.5 D5:0.5 C5:0.5 Bb4:0.5 C5:0.5 Eb5:1", "Eb5:1 C5:1 Ab4:1 C5:1",
       "R:0.5 D5:0.5 D5:0.5 C5:0.5 D5:2", "D5:0.5 D5:0.5 R:1 D5:2"]
M_CM = ["R:1 F4:0.5 Bb4:0.5 D5:1 C5:1", "A4:1 C5:0.5 F5:0.5 F5:1 R:1", "R:0.5 Bb4:0.5 D5:0.5 F5:0.5 D5:1 Bb4:1", "G4:2 Bb4:1 R:1",
        "R:1 D5:0.5 F5:0.5 F5:1 D5:1", "C5:1 A4:0.5 C5:0.5 F5:2", "R:0.5 G4:0.5 Bb4:0.5 Eb5:0.5 D5:1 C5:1", "D5:2 C5:1 R:1"]
HOOK = ["G5:0.5 R:0.5 G5:0.5 Bb5:0.5 A5:1 G5:1", "Bb5:0.5 R:0.5 Bb5:0.5 G5:0.5 Eb5:2", "C6:0.5 R:0.5 Bb5:0.5 G5:0.5 Eb5:1 C5:1", "D5:0.5 F#5:0.5 A5:0.5 C6:0.5 Bb5:1 A5:1",
        "G5:0.5 R:0.5 G5:0.5 Bb5:0.5 A5:1 G5:1", "Bb5:0.5 R:0.5 Bb5:0.5 C6:0.5 D6:2", "Eb6:0.5 D6:0.5 C6:0.5 Bb5:0.5 G5:1 Eb5:1", "F#5:1 A5:1 D6:2"]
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
M_A = [vary(l, i + 1) for i, l in enumerate(M_A)]; M_B = [vary(l, i + 2) for i, l in enumerate(M_B)]; M_C = [vary(l, i) for i, l in enumerate(M_C)]; M_CM = [vary(l, i + 1) for i, l in enumerate(M_CM)]
MEL = {"開幕": (HOOK[:4] * 2)[:7] + ["R:4"] if INTRO == "D" else ["R:4"] * 4 + HOOK[:4], "A1": M_A, "サビ1": M_C, "間奏": HOOK, "A2": M_A, "B2": M_B, "サビ2": M_C, "ディーラーの手番": ["R:4"] * 8,
       "Cメロ": M_CM, "落ちサビ": M_C[:8], "サビ3": M_C, "大サビ": M_C[8:], "後奏": HOOK[:6] + ["D5:0.5 D5:0.5 R:1 D5:2", "R:4"]}
for _k, _v in MEL.items():
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1].rstrip("!,")) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)
def vswing(l):                                                 # 歌: 8分の裏で始まる音を swing/6 拍おくらせる（伴奏のはねとそろえる）
    t = [[x.split(":")[0], float(x.split(":")[1])] for x in l.split()]; d = SWING / 6
    st = [sum(x[1] for x in t[:j]) for j in range(len(t))]
    for j in range(1, len(t)):
        if abs(st[j] % 1 - 0.5) < 1e-6 and t[j][1] > d * 2 and t[j - 1][1] > d:
            t[j - 1][1] += d; t[j][1] -= d
    return " ".join(f"{n}:{round(v, 4):g}" for n, v in t)

# 歌詞（1小節の音の数＝かなの数。「っ」「ー」なし・曲名の言葉なし。カード・数・ディーラーはたとえで）
LYR = {"A1": ["くばられた", "にまい", "はあとのえ", "ときみ", "となりのせき", "ほほえむ", "かおのうらに", "なにが",
              "かくれてるの", "よめない", "あといちまい", "ひくか", "とめておくか", "まよいの", "ゆびさき", "ふるえ"],
       "A2": ["ささやいた", "きみの", "そのことば", "ふせた", "うらがえしの", "ままでは", "わからないよ", "きもち",
              "めをそらさず", "みつめる", "きみのてもと", "こいん", "かけているの", "このむね", "しずかに", "わらう"],
       "B2": ["ひけばまけ", "とめたらね", "きえてしまう", "かもね", "こわいけれど", "いまなら", "いえるよ", "ねえ"],
       "サビ1": ["ひいてみる", "このてで", "こえたらまけ", "だけど", "とまらない", "このきもち", "にじゅういち", "まで",
               "ふるえても", "めくるから", "きみのこたえ", "みせて", "かけるものは", "このこい", "すべてを", "かける"],
       "サビ2": ["ふせたまま", "じゃだめだ", "おもてむけて", "ほしい", "きみのかお", "よみきれず", "それでいい", "ひく",
               "えらぶのは", "じぶんだよ", "うんじゃなくて", "きみを", "えらんだのは", "わたしだ", "さいごの", "ひとつ"],
       "Cメロ": ["もしもね", "ふたりで", "そろえたら", "ほら", "きみのて", "わたしの", "てがそろい", "かつ"],
       "落ちサビ": ["だれもまだ", "しらない", "つぎのかずは", "なにか", "わからない", "だからいい", "だからひく", "いま"],
       "サビ3": ["ひいてみる", "このてで", "こえたらまけ", "だけど", "とまらない", "このきもち", "にじゅういち", "まで",
               "ふるえても", "めくるから", "ふたりのかず", "そろえ", "かけたものは", "このこい", "すべてを", "かけた"],
       "大サビ": ["いまひくよ", "さいごまで", "にげないから", "みてて", "きみのとなり", "わらうよ", "すべてを", "かけて"]}
BAD = [(_k, _j, _w, len(morae(_w)), sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))) for _k, _v in LYR.items() for _j, _w in enumerate(_v)
       if len(morae(_w)) != sum(1 for x in MEL[_k][_j].split() if not x.startswith("R"))]
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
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
        out.append(f"{n}:{L:g}{mk}"); pos += L; first = False
    return " ".join(out)
MODE = {"verse": "verse", "pre": "pre", "chorus": "chorus", "intro": "chorus", "solo": "chorus", "bridge": "soft", "outro": "soft"}

# ================= 楽器 =================
# 2026-12-12 人間「シンセの音が少し強い。音がでかいんじゃなくて、なんか強い。空間系のエフェクトがあると良いかも」「このエコーいらない。空間系のFXを入れてってこと」
# → 角を丸め（高い所と中域のでっぱりを下げる）、遅れの音（エコー）は使わず、プレートの残響と左右の広がりで、まわりの空間にとけるようにした
LEAD = S.track("主役（今どきのリード）", "lead", patch="modernLead", volume=0.15, pan=0.0, reverb=0.3,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 3900, "q": 0.5}, {"type": "eq", "low": -2, "mid": -1.5, "midHz": 1800, "high": -4},
                   {"type": "plate", "mix": 0.32, "size": 1.6, "tone": -0.2}, {"type": "widen", "mix": 0.35}])
LEAD2 = S.track("主役の重ね（ベルのはじく音）", "lead", patch="kfbFmBellPluck", volume=0.05, pan=0.0, reverb=0.3,
                fx=[{"type": "plate", "mix": 0.35, "size": 1.8, "tone": -0.2}, {"type": "widen", "mix": 0.4}])
EXTRA = _os.environ.get("EXTRA", "organ")                      # 2026-12-12 人間「全体的に曲に1つ音源追加していいかも」→ 候補（organ・vibes・clav）から「1で」＝オルガン
EXP = {"organ": ("足した音（オルガン）", "drawbarOrgan", 0.035, 58), "vibes": ("足した音（ビブラフォン）", "vibraphone", 0.05, 67), "clav": ("足した音（クラビネット）", "clavinet", 0.04, 62)}.get(EXTRA)
EX = [S.track(f"{EXP[0]}{i + 1}", "keys", patch=EXP[1], volume=EXP[2], pan=(-0.25, 0.25, 0.0)[i], reverb=0.3, fx=[{"type": "plate", "mix": 0.2, "size": 1.4, "tone": -0.2}]) for i in range(3)] if EXP else []
def extra(b, kd, i):
    if not EX: return
    c = EXP[3]
    if EXTRA == "organ":
        pat = {"verse": "R:0.5 ?:0.5, R:1 ?:0.5, R:1.5", "chorus": "?:4", "solo": "?:2 ?:2", "pre": "?:2 ?:2", "bridge": "?:4", "intro": "?:4", "outro": "?:4"}[kd]
    elif EXTRA == "vibes":
        pat = {"verse": "R:1 ?:0.5, R:1 ?:0.5, R:1", "chorus": "R:0.5 ?:1, R:0.5 ?:2,", "solo": "R:1 ?:0.5, R:1 ?:0.5, R:1", "pre": "?:1, R:1 ?:1, R:1", "bridge": "?:2, ?:2,", "intro": "R:0.5 ?:1, R:0.5 ?:2,", "outro": "R:0.5 ?:1, R:0.5 ?:2,"}[kd]
    else:
        pat = {"verse": "R:0.5 ?:0.25, R:0.75 ?:0.25, R:0.25 ?:0.25, R:1.75", "chorus": "R:0.5 ?:0.5, R:0.5 ?:0.5, R:0.5 ?:0.5, R:0.5 ?:0.5,", "solo": "R:0.5 ?:0.5, R:0.5 ?:0.5, R:0.5 ?:0.5, R:0.5 ?:0.5,",
               "pre": "?:0.5, R:0.5 ?:0.5, R:0.5 ?:0.5, R:0.5 ?:0.5, R:0.5", "bridge": "R:1 ?:0.5, R:2.5", "intro": "R:0.5 ?:0.5, R:0.5 ?:0.5, R:0.5 ?:0.5, R:0.5 ?:0.5,", "outro": "R:0.5 ?:0.5, R:0.5 ?:0.5, R:0.5 ?:0.5, R:0.5 ?:0.5,"}[kd]
    held(EX, b, c, pat)
CARD = S.track("カードのピアノ", "piano", volume=0.07, pan=0.15, reverb=0.28)
BASS = S.track("指弾きのベース", "bass", **{**rock_bass_spec(0.2), "ampDrive": 0.1})
CSP = lambda v, pn, sus: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "reverb": 0.2, "humanPitch": 0, "sustain": sus, "release": 0.4,
                          "fx": [{"type": "filter", "kind": "highpass", "freq": 130, "q": 0.7}]}
GL = [S.track(f"Lギター（クリーンの刻み）{i + 1}弦め", "guitar", **CSP(0.065, -0.6, 0.9)) for i in range(6)]
GR = [S.track(f"Rギター（クリーン）{i + 1}弦め", "guitar", **CSP(0.06, 0.6, 2.0)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 1661), G2.Strummer(GR, S, 1662)
PIANO = [S.track(f"ピアノ{i + 1}", "piano", volume=0.04, pan=0.0, reverb=0.26) for i in range(3)]
PAD = [S.track(f"うしろの広がり{i + 1}", "pad", patch="surgePadVerbPad", volume=0.01, pan=(-0.3, 0.3, 0.0)[i], reverb=0.4, fx=[{"type": "filter", "kind": "lowpass", "freq": 4200, "q": 0.6}]) for i in range(3)]
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.03, pan=0, reverb=0.3)

def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def sh_open(b):
    c = simple(S.chords[b]); return G2.open_shape(c) or G2.low_shape(c, with_third=True)
TRI = [None]
def strum(b, pl, pr):
    c = simple(S.chords[b]); TRI[0] = G2.triad(c, TRI[0], top_lo=66, top_hi=74, groups=((2, 3, 4), (3, 4, 5)))
    SL.bar(b, pl, sh_open(b)); SR.bar(b, pr, TRI[0])
ARP_R = ("0-3-1-4-2---3-1-", "0---4-2-3-0---2-")          # 右のエレキ: 間をあけた分散和音（上下になぞるだけにしない並び）
ST_A = ("D-------D-u---u-", "D---D-u---u-D-u-")         # A: アコギはやわらかく、すき間を残す
ST_B = ("D-u-D-u-D-u-D-u-", "D---D-u-D-u-D-U-")
ST_C = ("D-u-D-U-D-u-D-u-", "D-u-D-u-D-U-D-u-", "D---D-u-D-u-D-u-", "D-u-D---D-u-D-U-")
def bline(b, pat, steps, lo=28):
    ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else root(ch); r = lo + ((PCX[bn] - lo) % 12)
    cp = {x % 12 for x in voice(ch, 60, 4)}
    ok = {pc for pc in SCL if pc in cp or not any((pc - c) % 12 in (1, 11) for c in cp)} | cp | {r % 12}
    L = [m for m in range(r - 12, r + 25) if m % 12 in ok]; z = L.index(r)
    st = steps.split(); n = pat.count("x")
    seq = [L[z - 1] if x == "a" else L[z + int(x)] for x in (st * 16)[:n]]
    it = iter(seq); BASS.bar(b, grid(pat, lambda i: next(it)))
BV = (("x-----x-----x---", "0 0 4"), ("x---------x---x-", "0 4 2"), ("x-----x---x-----", "0 7 4"), ("x-------x-----x-", "0 2 a"))   # この曲の型（A: 付点で歩く）
BC = (("x-----x-x-------", "0 0 4"), ("x-----x-x---x---", "0 0 4 2"), ("x-----x-x-----x-", "0 7 4 2"), ("x-----x---x-x---", "0 0 2 a"))   # サビ: 付点のあとに8分
BB = (("x---x-----x-x---", "0 0 4 2"), ("x---x-----x-x-x-", "0 0 7 4 a"))
LIB = Library(seed=1661); TR = _rnd.Random(1661)
GR_ = {"verse": [dict(k="X.....x...X.....", s="........X.......", h="x.xxx.xxx.xxx.xx"), dict(k="X.....x.....x...", s="........X.....o.", h="x.xxx.xxx.xxx.xO")],   # A: 半分の重さに、はずむ16分
       "pre": [dict(k="X.......X..x....", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X..x....X.......", s="....X..o....X..o", h="x.x.x.x.x.x.x.xO")],    # B: 8ビートで坂をのぼる
       "ride": [dict(k="X.....x.X.......", s="....X.......X...", h=NO, c="r.r.u.r.r.r.u.r."), dict(k="X.....x.X..x....", s="....X..o....X...", h=NO, c="r.r.u.r.r.r.u.r.")],   # サビ: ライドでゆったり
       "open": [dict(k="X.....x.X.x.....", s="....X.......X...", h="x.O.x.O.x.O.x.O."), dict(k="X.....x.X..x..x.", s="....X..o....X.o.", h="x.O.x.O.x.O.x.Ox")],   # サビ3の後半: オープンハイハット
       "still": [dict(k="X...............", s=NO, h="........x.......", t=NO, c=NO), dict(k="X.......x.......", s=NO, h="........x...x...", t=NO, c=NO)]}     # Cメロ: ほとんど鳴らさない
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
        f = LIB.gmd_fill_bar(bpm=140, energy=(0.45, 0.9))
        if f: bar.update({k: f[k] for k in "kshtc"})
        else: put_lin(bar, TR.choice(LIN8))
    if crash_: bar["c"] = "C" + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)
def fill_at(i, L):
    if i == L - 1: return TR.choice(("gmd", "lin8"))
    return "lin4" if i % 4 == 3 else None


# ================= この曲のリズム =================
ARP_R = ("0-2-1---3-1-2---", "0---2-3-1-0---2-")
ST_A = ("D-----u-D-------", "--u-D-----u-D---")          # A: 2拍・4拍の裏を軽く刻む（シャッフルの「チャッ」）
ST_B = ("D-u-D-u-D-u-D-u-", "D---D-u-D-u-D-u-")
ST_C = ("D-u-D-u-D-u-D-U-", "D-u-D-U-D-u-D-u-", "D---D-u-D-u-D-u-", "D-u-D---D-u-D-U-")
BB = (("x---x---x---x---", "0 0 4 2"), ("x---x---x-x-x-x-", "0 0 4 2 a 7"))
BC = (("x--x----x-x-----", "0 0 4 2"), ("x--x----x-x---x-", "0 0 7 0 a"), ("x--x----x-x-----", "0 4 0 2"), ("x--x----x-x---x-", "0 0 2 4 a"))   # サビ: 1拍目と2拍目の裏
GR_ = {"verse": [dict(k="X.......X.......", s="....o.......X...", h="....x.......x...", c="r...r.r.r...r.r."), dict(k="X.....x.X.......", s="....o.......X..o", h="....x.......x...", c="r...r.r.r...r.r.")],   # A: ライドの「チン・チキ」
       "pre": [dict(k="X.......X..x....", s="....X..o....X...", h="x.x.x.x.x.x.x.x."), dict(k="X..x....X.......", s="....X..o....X.o.", h="x.x.x.x.x.x.x.xO")],
       "cho": [dict(k="X..x....X.x.....", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X..x....X.x...x.", s="....X..o....X...", h="x.x.x.x.x.x.x.O.")],   # サビ: 2拍目の裏にキック
       "dealer": [dict(k="X.......X.......", s="....X.......X...", h="..x...x...x...x.", c=NO), dict(k="X.......X..x....", s="....X.......X..o", h="..x...x...x...x.", c=NO)],
       "still": [dict(k="X...............", s=NO, h="....x.......x...", t=NO, c=NO), dict(k="X.......X.......", s=NO, h="....x.......x...", t=NO, c=NO)]}
def walk(b):                                                   # A: 歩くベース（1拍1音。根音→和音の音→和音の音→次の根音へ半音で近づく）
    r = low_root(S.chords[b], 40); nx = low_root(S.chords[b + 1], 40) if b + 1 < S.nb else r
    pcs = sorted({v % 12 for v in voice(S.chords[b], 60, 4)}); tones = [m for m in range(r, r + 13) if m % 12 in pcs]
    t2 = tones[min(1, len(tones) - 1)]; t3 = tones[min(2, len(tones) - 1)]
    ap = nx + (1 if nx < t3 else -1)
    BASS.bar(b, f"{N(r)}:1 {N(t2)}:1 {N(t3)}:1 {N(ap)}:1")
def card(b, k):                                                # カードのピアノ: 高いオクターブを短く（めくる手つき）
    pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}; ts = [m for m in range(79, 96) if m % 12 in pcs]
    a_, b_ = ts[k % len(ts)], ts[(k + 2) % len(ts)]
    pat = ["R:1 A:0.25, R:0.75 R:1 B:0.25, R:0.75", "R:0.5 A:0.25, R:1.25 B:0.25, R:0.25 A:0.25, R:1.25", "R:2 A:0.25, R:0.25 B:0.25, R:1.25"][k % 3]
    CARD.bar(b, pat.replace("A:", N(a_) + ":").replace("B:", N(b_) + ":"))

def lo_of(b): return G2.low_shape(simple(S.chords[b]), with_third=True)
def kime(b):                                                   # 2＋1 のキメ「ジャ・ジャ・（間）・ジャーン」
    put_bar(D, b, dict(k="X.X.....X.......", s="X.X.....X.......", h=NO, t=NO, c="C.C.....C......."))
    SL.bar(b, "D-U-----D-------", lo_of(b)); SR.bar(b, "D-U-----D-------", sh_open(b)); BASS.bar(b, f"{N(low_root(S.chords[b], 40))}:0.5 {N(low_root(S.chords[b], 40))}:0.5 R:1 {N(low_root(S.chords[b], 40))}:2")
# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if VOCAL and n in LYR:                               # 歌う所: 主役のシンセは鳴らさない（歌をなぞるリードはなし）
        sw = vswing(ln); V.bar(b, sw); LY.bar(b, sw, LYR[n][i])
    elif ln != "R:4":
        pl = phrase(ln, MODE[kd]); LEAD.bar(b, pl); LEAD2.bar(b, pl)
    if n == "開幕" and INTRO == "B":                      # 案B: キメを4分で「ジャン・ジャン・（間）・ジャーン」（はねない位置）。間はベースが歩く
        if i in (0, 2):
            put_bar(D, b, dict(k="X...X.......X...", s="X...X.......X...", h=NO, t=NO, c="C...C.......C..."))
            SL.bar(b, "D---D-------D---", lo_of(b)); SR.bar(b, "D---D-------D---", sh_open(b)); r_ = N(low_root(S.chords[b], 40)); BASS.bar(b, f"{r_}:1 {r_}:1 R:1 {r_}:1"); held(PAD, b, 62, "?:4")
        elif i == 1: walk(b); card(b, 0); put_bar(D, b, dict(k=NO, s=NO, h="..x...x...x...x.", t=NO, c=NO))
        elif i == 3:
            strum(b, "D-u-D-u-D-U-D-U-", "D-u-D-u-D-U-D-U-"); bline(b, "x-x-x-x-x-x-x-x-", "0 0 0 0 4 4 7 7")
            put_bar(D, b, dict(k="X.......X.X.X.X.", s="....X...XXXXXXXX", h=NO, t=NO, c="C...............")); RIS.bar(b, "D4:4")
        else:
            strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); bline(b, *BC[i % 4]); drum(b, "cho", fill=fill_at(i, L), crash_=i == 4, i=i); held(PAD, b, 64, "?:4"); held(PIANO, b, 67, "R:0.5 ?:1.5, R:0.5 ?:1.5,")
    elif n == "開幕" and INTRO == "D":                    # 案D: いきなり全員のグルーヴでフック。最後の小節に 2＋1 のキメを置いて A へ
        if i < 7:
            strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); bline(b, *BC[i % 4]); drum(b, "cho", fill=None, crash_=i in (0, 4), i=i); held(PAD, b, 64, "?:4"); held(PIANO, b, 67, "R:0.5 ?:1.5, R:0.5 ?:1.5,")
        else: kime(b)
        if i in (0, 4): card(b, 2)
    elif n == "開幕":                                       # いきなり全員で「ジャ・ジャ・（間）・ジャーン」。間にカードを1枚めくり、もう一度キメ、フィルから全員でフック
        if i in (0, 2): kime(b); held(PAD, b, 62, "?:4")
        elif i == 1: card(b, 0); put_bar(D, b, dict(k=NO, s="..............oo", h=NO, t=NO, c=NO))
        elif i == 3:
            strum(b, "D-u-D-u-D-U-D-U-", "D-u-D-u-D-U-D-U-"); bline(b, "x-x-x-x-x-x-x-x-", "0 0 0 0 4 4 7 7")
            put_bar(D, b, dict(k="X.......X.X.X.X.", s="....X...XXXXXXXX", h=NO, t=NO, c="C...............")); RIS.bar(b, "D4:4")
        else:
            strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); bline(b, *BC[i % 4]); drum(b, "cho", fill=fill_at(i, L), crash_=i == 4, i=i); held(PAD, b, 64, "?:4")
            held(PIANO, b, 67, "R:0.5 ?:1.5, R:0.5 ?:1.5,")
    elif kd == "verse":                                  # A: 歩くベース・ライド・ギターは裏を軽く刻む
        SL.bar(b, ST_A[i % 2], lo_of(b))
        if i >= 8 or n == "A2": SR.arp(b, ARP_R[i % 2], sh_open(b))
        walk(b); drum(b, "verse", fill=fill_at(i, L) if i % 4 == 3 else None, crash_=i == 0, i=i)
        if i % 4 == 1: card(b, i)
    elif kd == "pre":                                    # B: 迷って、のぼっていく
        strum(b, ST_B[i % 2], ST_B[(i + 1) % 2]); held(PAD, b, 62 + i // 2, "?:4")
        drum(b, "pre", fill=fill_at(i, L), crash_=i == 0, i=i); bline(b, *BB[i % 2])
        if i == L - 2: RIS.bar(b, "D4:8")
    elif kd == "chorus":                                 # サビ: 2拍目の裏にキック。最後の小節は 2＋1 のキメ
        if i == L - 1 and n != "大サビ": kime(b)
        else:
            strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); drum(b, "cho", fill=fill_at(i, L), crash_=i % 4 == 0, i=i); bline(b, *BC[i % 4])
        held(PAD, b, 64, "?:4"); held(PIANO, b, 67, "R:0.5 ?:1.5, R:0.5 ?:1.5,")
    elif n == "間奏":                                     # 主役のフック
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); bline(b, *BC[i % 4]); drum(b, "cho", fill=fill_at(i, L), crash_=i % 4 == 0, i=i)
    elif n == "ディーラーの手番":                           # ベースとドラムとカードのピアノだけ。ディーラーが1枚ずつめくる
        walk(b); drum(b, "dealer", fill=fill_at(i, L) if i % 4 == 3 else None, i=i); card(b, i)
        if i >= 4: SR.arp(b, ARP_R[i % 2], sh_open(b))
        if last: RIS.bar(b, "D4:4")
    elif n == "Cメロ":                                    # ここだけ明るい和音（変ロ長調）。21 がそろう予感
        SR.arp(b, ARP_R[i % 2], sh_open(b)); SL.bar(b, ST_A[i % 2], lo_of(b)); held(PAD, b, 64, "?:4"); held(PIANO, b, 65, "R:1 ?:1, R:1 ?:1,")
        walk(b); drum(b, "verse", fill="lin8" if last else None, crash_=i == 0, i=i)
    elif n == "落ちサビ":                                 # 歌とピアノだけ
        held(PIANO, b, 64, "?:2, ?:2,"); drum(b, "still", i=i)
        if last: put_bar(D, b, dict(k="X...............", s="........o.o.oOOO", h=NO, t=NO, c=NO)); RIS.bar(b, "D4:4")
    elif n == "後奏":                                     # フックのあと、2＋1 のキメで全員が止まり、カードのピアノの1音（エース）だけが残る
        if i < 6:
            strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); bline(b, *BC[i % 4]); drum(b, "cho", fill=fill_at(i, 6) if i == 5 else None, crash_=i % 4 == 0, i=i); held(PAD, b, 64, "?:4")
        elif i == 6: kime(b)
        else: CARD.bar(b, "R:1 G6:3,")
for b in range(S.nb):                                          # 足した音: 開幕の止める所・ディーラーの手番・落ちサビ・最後の2小節は休む
    n, i, L, kd = S.scene_of(b)
    if (n == "開幕" and i < 4) or n in ("ディーラーの手番", "落ちサビ") or (n == "後奏" and i >= 6) or (kd == "chorus" and i == L - 1 and n != "大サビ"): continue
    extra(b, kd, i)
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.fade_out = 0
S.desc = ("仮: 眠れない辞書のシンプルさを見本に、140 で書いた歌もののポップロック。ト短調（Cメロだけ変ロ長調）・8分をはねるシャッフル。コンセプト「ブラックジャック」。この曲だけの音「カードのピアノ」（高いオクターブを短く）。"
          "全員の 2＋1 のキメで始まり、1番は B なしでサビへ。A は歩くベースとライド、サビの終わりは 2＋1 のキメ、ディーラーの手番はベースとドラムとカードのピアノだけ。最後はキメで止まり、ピアノの1音だけが残る。自作")
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, final_gain, scene_gain
path = _sys.argv[1]
js = load(path)
for _st in (SL, SR): _st.velocity(js)
save(path, js)
final_gain(path, {"開幕": 2.2, "A1": 2.4, "サビ1": 1.7, "間奏": 1.2, "A2": 1.1, "B2": 1.4, "サビ2": 1.9, "ディーラーの手番": 2.0, "Cメロ": 1.8, "落ちサビ": 1.8, "サビ3": 2.1, "大サビ": 2.2, "後奏": 1.6})
scene_gain(path, S, {"A1": 0.85, "A2": 0.88, "サビ1": 1.12, "サビ2": 1.15, "Cメロ": 0.92, "落ちサビ": 0.85, "サビ3": 1.2, "大サビ": 1.25}, only=lambda p: "主役" not in p["role"])
js = load(path); drum_center(js); js["human"] = 0.3; js["guitarWobble"] = False; js["swing"] = SWING; js["swing16"] = 0.0
MIXDB = {"指弾き": -4.0, "ピアノ": 6.0, "ギター": 3.0, "主役": 4.5, "主役の重ね": -4, "うしろの広がり": -0.5, "カード": 1.0}     # ミックスダウン（サビ1 20+16）で測って決めた: 主役 −1.5
if VOCAL:
    for _k in ("ギター", "ピアノ", "うしろの広がり"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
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
        if k == "verse":                                     # A: ささやくように。裏の音は弱く、句の終わりは短く切る
            if x["pos"] % 1: mk += "?"
            if x["tail"] and L_ >= 1: mk += "\\"
        elif k == "pre":                                     # B: 迷いながら上へ。句の頭は強く、上がる線をしゃくる
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 3: mk += "/"
            if x["tail"] and L_ >= 2: mk += "~"
        elif k == "chorus":                                  # サビ: 勝負に出る。高い F5・F#5 はしゃくって強く、句の頭は強く、のばしはゆらす
            if x["midi"] >= 77: mk += "!/"
            elif x["head"]: mk += "!"
            elif L_ <= 0.5 and x["pos"] % 1: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
        elif k == "bridge":                                  # Cメロ・落ちサビ: そっと。短い音は弱く、のばしはゆらす
            if L_ <= 0.6: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 8, "pre": 12, "chorus": 18, "bridge": 12, "outro": 10, "intro": 10, "solo": 8},
                 scoop=0.1, slash=0.35, vib_min_beats=1.5, vib_start=0.45, auto=0.55, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.14, "pre": 0.04, "chorus": 0.14, "bridge": -0.18}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.2 if k_ in ("pre", "bridge") else 0.06)
            dyn += [[st, base[k_] + lift - 0.06], [st + 3, base[k_] + lift + 0.06], [st + 7.5, base[k_] + lift]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="clear")
    harmony(path, S, [("大サビ", 0, 8, Key("G", "minor", 4))], steps=2, vol=0.28)
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
