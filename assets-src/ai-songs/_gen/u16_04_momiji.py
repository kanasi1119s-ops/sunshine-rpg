# U16-04「楓のしおり」（仮）— 2026-12-11 人間「眠れない辞書みたいなシンプルな曲を作って。テンポ100。コンセプト、秋、楓、紅葉」（BGM と歌入りの両方）
# 眠れない辞書のシンプルさ（主役のシンセ・左右のギター・指弾きのベース・Naked Drums・目立たないピアノと広がり、転調なし）を見本に、100 で書いた新しい曲。
# 物語: 去年きみと拾った赤い葉を、本にはさんでいた。秋、ひとりで同じ紅葉の坂をのぼる。赤くなるのは葉だけじゃない。
# この曲だけの音: 「落ち葉」。高いピアノの単音が、1枚ずつ上から下へ落ちるように鳴る。始まりは落ち葉だけ、サビでは4小節ごとに句の終わりに落ちる。
# 形: 葉が落ちる（落ち葉だけ）→ 前奏（アコギとフック）→ A1 → B1 → サビ1（ライド）→ 間奏 → A2（短め）→ B2 → サビ2 → Cメロ（ほとんど鳴らさない・暗い和音）→ サビ3 → 後奏（フェードアウト）
# これまでの曲と変えたところ: 始まり（落ち葉の単音だけ）・終わり（フェードアウト）・16分を少しはずませる・サビは4つ打ちにせずライド・左はアコギ・主役の音は新しく選ぶ
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("99", "u16-04-momiji", "楓のしおり（仮）", "A Maple Leaf Bookmark", 100, 4, "Bb", "major", "歌もののポップロック（100・眠れない辞書の形を見本に）")
S.kit = "naked"; S.flags = "--bass finger " + S.flags + " --space room --space-wet 0.16"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.4

HK = ["Bbmaj7", "Gbmaj7", "Ebmaj7", "Fsus4"]
CHO = ["Bbmaj7", "Cm7", "Dm7", "Ebmaj7", "Gm7", "F/A", "Bbmaj7", "Gbmaj7", "Ebmaj7", "Fsus4", "Dm7", "Gm7", "Cm7", "Abmaj7", "Bb/F", "F7"]   # のぼる I ii iii IV と、秋の光の ♭VI・♭VII
CH = {"葉が落ちる": HK, "前奏": HK * 2,
      "A1": ["Bbmaj7", "F/A", "Gm7", "Bb7", "Ebmaj7", "Ebm6", "Dm7", "G7", "Cm7", "F/C", "Bbmaj7", "Gm7", "Ebmaj7", "F/Eb", "Dm7", "F7sus4"],
      "B1": ["Gm7", "Gm7/F", "Ebmaj7", "Bb/D", "Cm7", "Dm7", "Ebmaj7", "F7sus4"], "サビ1": CHO, "間奏": HK}
CH["A2"] = CH["A1"][:8]; CH["B2"] = CH["B1"]; CH["サビ2"] = CHO
CH["Cメロ"] = ["Gm7", "Ebmaj7", "Cm7", "D7", "Gm7", "Ebmaj7", "Abmaj7", "F7sus4"]
CH["サビ3"] = CHO; CH["後奏"] = HK * 2
KIND = {"葉が落ちる": "intro", "前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "A2": "verse", "B2": "pre", "サビ2": "chorus",
        "Cメロ": "bridge", "サビ3": "chorus", "後奏": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {10, 0, 2, 3, 5, 7, 9}

# ================= 旋律（歌の高さで書く）=================
M_A = ["R:1 D5:0.5 C5:0.5 Bb4:1 F4:1", "R:0.5 A4:0.5 C5:0.5 C5:0.5 D5:0.75 C5:0.25 A4:1",
       "Bb4:0.5 G4:0.5 Bb4:0.5 D5:1.5 C5:0.5 R:0.5", "Ab4:0.5 G4:0.5 F4:1 R:2",
       "R:0.5 G4:0.5 G4:0.5 Bb4:0.5 Eb5:0.5 D5:0.5 Bb4:0.5 G4:0.5", "Gb4:0.5 Gb4:0.5 Bb4:0.5 C5:0.5 Eb5:0.5 Db5:0.5 C5:0.5 Bb4:0.5",
       "A4:0.5 A4:0.25 Bb4:0.25 C5:0.5 D5:0.5 C5:0.5 A4:0.5 F4:0.5 R:0.5", "G4:1.5 B4:1.5 R:1",
       "R:0.5 Eb5:0.5 D5:0.5 C5:0.5 G4:0.5 Bb4:0.5 C5:1", "A4:1 C5:0.5 A4:0.5 F4:0.5 G4:1 R:0.5",
       "D5:0.5 D5:0.5 F5:0.5 D5:0.5 C5:0.5 A4:1 R:0.5", "Bb4:0.75 A4:0.25 G4:1 D4:0.5 F4:1 R:0.5",
       "R:0.5 G4:0.5 Bb4:0.5 D5:0.5 Eb5:0.5 D5:0.5 C5:0.5 Bb4:0.5", "C5:0.5 C5:0.5 A4:0.5 F4:0.5 A4:0.5 C5:1 R:0.5",
       "R:0.5 D5:0.5 C5:0.5 A4:0.5 F4:0.5 A4:0.5 D5:0.5 C5:0.5", "Bb4:1 C5:0.5 Eb5:0.5 F5:2"]
M_B = ["R:1 G4:0.5 Bb4:0.5 C5:0.5 D5:0.5 D5:0.5 C5:0.5", "Bb4:0.5 C5:0.5 D5:0.5 F5:1 D5:0.5 C5:0.5 R:0.5",
       "R:0.5 Bb4:0.5 C5:0.5 D5:0.5 Eb5:0.5 F5:0.5 Eb5:0.5 D5:0.5", "D5:1 C5:0.5 Bb4:0.5 A4:0.5 F4:1 R:0.5",
       "R:0.5 Eb5:0.5 Eb5:0.5 F5:0.5 Eb5:0.5 D5:0.5 C5:0.5 G4:0.5", "A4:0.5 D5:0.5 F5:1 D5:0.5 C5:0.5 A4:0.5 R:0.5",
       "G4:0.5 Bb4:0.5 Eb5:0.5 D5:0.5 F5:2", "Eb5:2 F5:1 R:1"]
M_C = ["R:0.5 F4:0.5 Bb4:0.5 C5:0.5 D5:1.5 C5:0.5", "Eb5:0.75 D5:0.25 C5:0.5 Bb4:0.5 G4:1 Bb4:0.5 R:0.5",
       "A4:0.5 Bb4:0.5 D5:0.5 F5:1 Eb5:0.5 D5:0.5 R:0.5", "C5:1 Bb4:0.5 G4:0.5 Bb4:1 C5:0.5 R:0.5",
       "R:1 D5:0.5 D5:0.5 Eb5:0.5 D5:0.5 Bb4:0.5 G4:0.5", "A4:0.5 C5:0.5 F5:1.5 Eb5:0.5 D5:0.5 R:0.5",
       "D5:0.5 C5:0.5 Bb4:0.5 C5:0.5 D5:0.5 F5:0.5 Eb5:1", "Db5:2 Bb4:1 R:1",
       "R:0.5 G4:0.5 Bb4:0.5 Eb5:0.5 D5:1 C5:0.5 Bb4:0.5", "Bb4:0.5 C5:0.5 Eb5:0.5 F5:0.5 Eb5:0.5 C5:1 R:0.5",
       "D5:0.5 F5:0.5 D5:0.5 C5:0.5 A4:1.5 R:0.5", "G4:0.5 Bb4:0.5 C5:0.5 D5:0.5 Bb4:1 R:1",
       "R:0.5 Eb5:0.5 Eb5:0.5 D5:0.5 C5:0.5 Bb4:0.5 C5:1", "Eb5:1 C5:0.5 Ab4:0.5 Bb4:0.5 C5:1 R:0.5",
       "D5:0.5 D5:0.5 C5:0.5 Bb4:0.5 F5:1 Eb5:0.5 D5:0.5", "C5:1 A4:1 Bb4:2"]
M_CM = ["D5:0.5 C5:0.5 Bb4:0.5 G4:0.5 A4:0.5 Bb4:1 R:0.5", "G4:1 Bb4:0.5 D5:0.5 C5:0.5 Bb4:1 R:0.5",
        "R:0.5 C5:0.5 Eb5:0.5 D5:0.5 C5:1 Bb4:1", "A4:1 F#4:1 D4:1 R:1",
        "Bb4:0.5 D5:0.5 F5:0.5 F5:0.5 D5:1 C5:0.5 R:0.5", "Bb4:0.5 G4:0.5 Bb4:0.5 D5:0.5 Eb5:1.5 R:0.5",
        "R:0.5 Ab4:0.5 C5:0.5 Eb5:1 Db5:0.5 C5:1", "Bb4:1 C5:1 F5:2"]
HOOK = ["F5:1 D5:0.5 C5:0.5 D5:1 F5:1", "Bb5:1.5 Ab5:0.5 F5:1 Db5:1", "R:0.5 G5:0.5 F5:0.5 Eb5:0.5 D5:1 Bb4:1", "C5:2 R:2",
        "F5:1 D5:0.5 C5:0.5 D5:1 F5:1", "Db6:1 Bb5:0.5 Ab5:0.5 Bb5:2", "R:0.5 G5:0.5 Bb5:0.5 G5:0.5 F5:1 D5:1", "Eb5:1 F5:1 C5:2"]
MEL = {"葉が落ちる": ["R:4"] * 4, "前奏": HOOK, "A1": M_A, "B1": M_B, "サビ1": M_C, "間奏": HOOK[4:], "A2": M_A[:8], "B2": M_B, "サビ2": M_C,
       "Cメロ": M_CM, "サビ3": M_C[:15] + ["C5:1 D5:1 F5:2"], "後奏": HOOK}
for _k, _v in MEL.items():
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1].rstrip("!,")) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)

# 歌詞（1小節の音の数＝かなの数。「っ」「ー」なし・曲名の言葉（楓・しおり）なし。赤い葉・坂・本はたとえで）
LYR = {"A1": ["ひらいた", "ほんのあいだ", "あかいはが", "ねむる", "きょねんのあきに", "ふたりでみつけた", "てのひらのかたち", "のは",
              "ほそいすじが", "まだのこる", "いろはすこし", "あせたけど", "ゆびでなぞれば", "きみのこえが", "かみのおくから", "わらうよ"],
       "A2": ["ことしも", "さかはあかく", "ひとりきり", "のぼる", "あしもとでなる", "かさかさかわいた", "おとはかぜのこえ", "かな"],
       "B1": ["のぼりきれば", "まちがみえる", "きみがすきだと", "いうけしき", "あのひとおなじ", "そらのいろが", "ここにまだ", "ある"],
       "B2": ["かぜがふけば", "はがまいだす", "あかやきいろの", "あめになる", "まぶたとじても", "うらがわまで", "あかいいろ", "まま"],
       "サビ1": ["そまるのは", "はだけじゃない", "ほほもむねも", "あかいまま", "きみのいない", "あきなのに", "あたたかいのは", "なぜ",
               "いちまいずつ", "おちるたびに", "ひとつずつ", "おもいだす", "わすれないよ", "このいろを", "ほんにはさんで", "とじる"],
       "サビ2": ["ゆれるのは", "てだけじゃない", "こえもむねも", "ゆれている", "きみのいない", "みちなのに", "まよわないのは", "なぜ",
               "ひとあしずつ", "のぼるたびに", "ひとつずつ", "ちかくなる", "ありがとうを", "このそらへ", "あかいさかみち", "ゆくよ"],
       "Cメロ": ["ふゆがきたら", "はもおちて", "えだだけが", "のこる", "それでもまた", "はるがきて", "あおいはが", "めぶく"],
       "サビ3": ["そまるのは", "はだけじゃない", "ほほもむねも", "あかいまま", "きみのいない", "あきなのに", "あたたかいのは", "なぜ",
               "いちまいずつ", "おちるたびに", "ひとつずつ", "おもいだす", "てをのばせば", "きみのいろ", "あきのそらへと", "かざす"]}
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
LEAD = S.track("主役（ガラスのような鍵盤）", "lead", patch="kfbDxGlassEp", volume=0.18, pan=0.0, reverb=0.24,     # 2026-12-11 人間「主役のシンセ変えよう」→ 候補E を選んだ（はじめは kfbOdinSquareLead）
               fx=[{"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.6}, {"type": "eq", "low": -2, "mid": 1.5, "midHz": 1100, "high": -3}, {"type": "pingpong", "beats": 0.75, "mix": 0.12, "feedback": 0.22}])
LEAD2 = S.track("主役の重ね（ベルのはじく音）", "lead", patch="kfbFmBellPluck",     # 人間「エレピも変えたい」→ 候補c（はじめは kfbDxTineEp）
                volume=0.07, pan=0.0, reverb=0.22, fx=[{"type": "filter", "kind": "lowpass", "freq": 5000, "q": 0.6}])
LEAF = S.track("落ち葉（高い鍵盤）", "piano", volume=0.075, pan=0.25, reverb=0.45, fx=[{"type": "pingpong", "beats": 0.75, "mix": 0.2, "feedback": 0.28}])
BASS = S.track("指弾きのベース", "bass", **{**rock_bass_spec(0.2), "ampDrive": 0.12})
AGS = lambda v, pn: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "sustain": 1.5, "bright": -0.5, "reverb": 0.2,
                     "fx": [{"type": "filter", "kind": "highpass", "freq": 90, "q": 0.7}, {"type": "filter", "kind": "lowpass", "freq": 6200, "q": 0.6}]}
CSP = lambda v, pn: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "reverb": 0.24, "humanPitch": 0, "sustain": 2.2, "release": 0.6,
                     "fx": [{"type": "filter", "kind": "highpass", "freq": 140, "q": 0.7}]}
GL = [S.track(f"Lアコギ{i + 1}弦め", "guitar", **AGS(0.09, -0.5)) for i in range(6)]
GR = [S.track(f"Rギター（クリーン）{i + 1}弦め", "guitar", **CSP(0.065, 0.55)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 1641), G2.Strummer(GR, S, 1642); SL.gap = 0.012
PIANO = [S.track(f"ピアノ{i + 1}", "piano", volume=0.04, pan=0.0, reverb=0.3) for i in range(3)]
PNL = S.track("ピアノ（左手）", "piano", volume=0.04, pan=0.0, reverb=0.3)
PAD = [S.track(f"うしろの広がり{i + 1}", "pad", patch="surgePadFifths6", volume=0.012, pan=(-0.3, 0.3, 0.0)[i], reverb=0.45, fx=[{"type": "filter", "kind": "lowpass", "freq": 4200, "q": 0.6}]) for i in range(3)]
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.018, pan=0, reverb=0.3)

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
LIB = Library(seed=1641); TR = _rnd.Random(1641)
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
        f = LIB.gmd_fill_bar(bpm=100, energy=(0.45, 0.9))
        if f: bar.update({k: f[k] for k in "kshtc"})
        else: put_lin(bar, TR.choice(LIN8))
    if crash_: bar["c"] = "C" + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)
def fill_at(i, L):
    if i == L - 1: return TR.choice(("gmd", "lin8"))
    return "lin4" if i % 4 == 3 else None


# ================= 落ち葉: 和音の高い音を、上から下へ1枚ずつ =================
LEAF_R = ["R:0.5 a:1.25 R:0.25 b:1 c:1", "a:1.5 R:0.5 b:0.75 R:0.25 c:1", "R:1 a:1 b:0.5 R:0.5 c:1", "R:0.25 a:1.25 R:0.5 b:1 R:0.5 c:0.5"]
def leaf_tones(b):
    pcs = {v % 12 for v in voice(S.chords[b], 60, 4)}
    return [m for m in range(80, 99) if m % 12 in pcs]
def leaves(b, k):
    t = leaf_tones(b); s = len(t) - 1 - (k % 2)
    a_, b_, c_ = t[s], t[max(0, s - 2)], t[max(0, s - 3 - (k % 3 == 2))]
    LEAF.bar(b, LEAF_R[k % 4].replace("a:", f"{N(a_)}:").replace("b:", f"{N(b_)}:").replace("c:", f"{N(c_)}:"))
def leaf_tail(b, k):
    t = leaf_tones(b); s = len(t) - 1 - (k % 2)
    LEAF.bar(b, f"R:3 {N(t[s])}:0.5 {N(t[max(0, s - 2)])}:0.5")
def lo_of(b): return G2.low_shape(simple(S.chords[b]), with_third=True)
# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if VOCAL and n in LYR:                               # 歌う所: 主役のシンセは鳴らさない（歌をなぞるリードはなし）
        V.bar(b, ln); LY.bar(b, ln, LYR[n][i])
    elif ln != "R:4":
        pl = phrase(ln, MODE[kd]); LEAD.bar(b, pl); LEAD2.bar(b, pl)
    if n == "葉が落ちる":                                 # 落ち葉の単音と、うしろでうっすら鳴る広がりとピアノの和音（すき間で音がやせないように）
        leaves(b, i); held(PAD, b, 62, "?:4"); held(PIANO, b, 60, "?:4,")
        if last: SL.bar(b, "------------D---", sh_open(b))
    elif n == "前奏":                                     # アコギとフック。後半でエレキ・ベース・ドラムが入る
        SL.bar(b, ST_A[i % 2] if i < 4 else ST_B[i % 2], sh_open(b)); held(PAD, b, 64, "?:4")
        if i < 2: leaves(b, i + 1)
        if i >= 4:
            SR.arp(b, ARP_R[i % 2], sh_open(b)); bline(b, *BV[i % 4])
            drum(b, "verse", fill=fill_at(i, L), crash_=i == 4, i=i)
        elif i == 3: put_bar(D, b, dict(k=NO, s="............x.xx", h=NO, t=NO, c=NO))
    elif kd == "verse":                                  # A: アコギはすき間を残し、エレキは後半から。半分の重さに、はずむ16分
        SL.bar(b, ST_A[i % 2], sh_open(b))
        if i >= 8 or n == "A2": SR.arp(b, ARP_R[i % 2], sh_open(b))
        drum(b, "verse", fill=fill_at(i, L) if i % 4 == 3 else None, crash_=i == 0, i=i); bline(b, *BV[i % 4])
        if (n == "A1" and i >= 8) or n == "A2": PNL.bar(b, f"{N(low_root(S.chords[b], 40))}:2, R:2")
    elif kd == "pre":                                    # B: 8ビートで坂をのぼる。広がりが少しずつ上へ
        strum(b, ST_B[i % 2], ST_B[(i + 1) % 2])
        if n == "B2" and last:                           # 止め: サビ2の前で、ドラムとベースが2拍めで引く（歌の「まま」だけが残る）
            put_bar(D, b, dict(k="X...............", s="....X...........", h="x.x.x...........", t=NO, c=NO)); bline(b, "x---------------", "0")
        else:
            drum(b, "pre", fill=fill_at(i, L), crash_=i == 0, i=i); bline(b, *BB[i % 2])
        held(PAD, b, 62 + i // 2, "?:4")
        if i == L - 2: RIS.bar(b, "D4:8")
    elif kd == "chorus":                                 # サビ: ライドでゆったり。4小節ごとに落ち葉。サビ3の後半はオープンハイハット
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); held(PAD, b, 64, "?:4"); held(PIANO, b, 67, "R:0.5 ?:1.5, R:0.5 ?:1.5,")
        drum(b, "open" if n == "サビ3" and i >= 8 else "ride", fill=fill_at(i, L), crash_=i % 4 == 0, i=i); bline(b, *BC[i % 4])
        if i % 4 == 3: leaf_tail(b, i // 4)
    elif n == "間奏":                                     # フックの後ろ半分
        strum(b, ST_B[i % 2], ST_B[(i + 1) % 2]); held(PAD, b, 64, "?:4"); bline(b, *BB[i % 2])
        drum(b, "pre", fill=fill_at(i, L), crash_=i == 0, i=i); leaves(b, i)
    elif n == "Cメロ":                                    # ほとんど鳴らさない。アコギの分散和音とピアノの左手、暗い和音
        SL.arp(b, ARP_R[(i + 1) % 2], sh_open(b)); held(PAD, b, 62, "?:4")
        PNL.bar(b, f"{N(low_root(S.chords[b], 40))}:4,"); bline(b, "x---------------", "0")
        drum(b, "still", fill="lin8" if last else None, i=i)
        if i >= 4: held(PIANO, b, 64, "R:2 ?:2,")
        if last: RIS.bar(b, "D4:4")
    elif n == "後奏":                                     # フックをくり返して、フェードアウト
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); held(PAD, b, 64, "?:4"); bline(b, *BC[i % 4])
        drum(b, "ride", fill=fill_at(i, L) if i % 4 == 3 else None, crash_=i == 0, i=i); leaves(b, i)
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.fade_out = 16
S.desc = ("仮: 眠れない辞書のシンプルさを見本に、100 で書いた歌もののポップロック。変ロ長調・転調なし。コンセプト「秋・楓・紅葉」。この曲だけの音「落ち葉」（高い鍵盤の単音）が上から下へ1枚ずつ落ちる。"
          "落ち葉だけで始まり、A は半分の重さにはずむ16分、サビはライドでゆったり、Cメロはほとんど鳴らさず暗い和音、最後はフックをくり返してフェードアウト。自作")
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, final_gain, scene_gain
path = _sys.argv[1]
js = load(path)
for _st in (SL, SR): _st.velocity(js)
save(path, js)
final_gain(path, {"葉が落ちる": 11.0, "前奏": 2.4, "A1": 2.2, "B1": 1.2, "サビ1": 1.8, "間奏": 1.5, "A2": 1.0, "B2": 1.2, "サビ2": 2.0, "Cメロ": 1.8, "サビ3": 2.3, "後奏": 1.6})
scene_gain(path, S, {"A1": 0.85, "A2": 0.88, "サビ1": 1.15, "サビ2": 1.18, "Cメロ": 0.9, "サビ3": 1.25, "後奏": 1.05}, only=lambda p: "主役" not in p["role"])
js = load(path); drum_center(js); js["human"] = 0.34; js["guitarWobble"] = False; js["swing16"] = 0.16; js["grooveFeel"] = "laid"
MIXDB = {"指弾き": -5.0, "ピアノ": 7.0, "ギター": 5.0, "アコギ": 4.0, "主役": 4.9, "主役の重ね": -4, "うしろの広がり": -0.5, "落ち葉": 3.0}     # ミックスダウン（サビ1 36+16）で測って決めた: 主役 −2.4（鍵盤の主役に変えたあと +2.3、そのあと人間「シンセの音大きい」で −3）・ベース − ドラム +0.5 → ベース −1・ギターとピアノが埋もれていたので上げる
if VOCAL:
    for _k in ("ギター", "アコギ", "ピアノ", "うしろの広がり"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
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
        if k == "verse":                                     # A: 本を開いて、ひとりごと。裏の音は弱く、句の終わりはそっと下げる
            if x["pos"] % 1: mk += "?"
            if x["tail"] and L_ >= 1: mk += "\\"
        elif k == "pre":                                     # B: 坂をのぼる。句の頭は強く、上がる線をしゃくる
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 3: mk += "/"
            if x["tail"] and L_ >= 2: mk += "~"
        elif k == "chorus":                                  # サビ: 高い F5 はしゃくって強く、句の頭は強く、のばしはゆらす
            if x["midi"] >= 77: mk += "!/"
            elif x["head"]: mk += "!"
            elif L_ <= 0.5 and x["pos"] % 1: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
        elif k == "bridge":                                  # Cメロ: 冬を思うように、全体を弱く。のばしはゆらす
            mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 8, "pre": 12, "chorus": 18, "bridge": 12, "outro": 10, "intro": 10, "solo": 8},
                 scoop=0.1, slash=0.35, vib_min_beats=1.5, vib_start=0.45, auto=0.55, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.14, "pre": 0.02, "chorus": 0.12, "bridge": -0.22}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.2 if k_ in ("pre", "bridge") else 0.06)
            dyn += [[st, base[k_] + lift - 0.06], [st + 3, base[k_] + lift + 0.06], [st + 7.5, base[k_] + lift]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="clear")
    harmony(path, S, [("サビ3", 0, 32, Key("Bb", "major", 4))], steps=2, vol=0.28)
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
