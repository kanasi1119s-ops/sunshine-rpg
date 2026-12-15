# U16-24「ブリキの戴冠式」（仮）— 2026-12-13 人間「眠らない辞書をに似た曲を、NIKKEバージョンで作りましょう。…クラウン＆チャイム、グレーテル＆ヘンゼルはセットにしましょう。」
#   → 14曲め（クラウン＆チャイム・2人で1曲）。2026-12-15 歌詞と表を見せ、人間「辞書を主体のオルタナティブロック、声はパンくずと同じにしよう。」
#   がれきの上の、ふたりきりの王国。王を名のるクラウンと、「お嬢さま」に忠誠をつくす家来のチャイム。錆びた椅子の玉座、石ころの宝。
# 眠れない辞書の曲調: 歌もののポップロック・まっすぐな8分・辞書の音色（nikke_tone）。98・ヘ長調 → ラスサビで半音上の変ト長調へ。
# オルタナ（パンくずの星座 ALT と同じ考え）: A は辞書のクリーンのアルペジオで静かに、B の後半・サビ・間奏で歪んだギター（見本3のパワーコード）が「静→轟」で入る。
# 声: パンくずの星座と同じ（キュートの本線＋クリア＋ウィスパーを3つ重ね・遠くから呼ぶ声・サビに1オクターブ下・深めの残響）。
#   クラウンは真ん中、チャイムの答える行は右へ。サビ2とラスサビはチャイムが3度下でハモる。
# この曲だけのもの: ①チャイムの鐘（シンセで作った鐘。5つの音のモチーフが曲の顔）②B の行進のスネア（付点）③ラスサビの転調 ④伴奏なしの声で終わる
# 和音（自作）: サビはベースが半音ずつ下がる（F → C/E → E♭maj7 → B♭/D → D♭maj7 → C7sus4）。王道進行（IV-V-iii-vi）は使わない。
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
import nikke_tone as NT
VOCAL = _os.environ.get("VB_VOCAL") == "1"
PREVIEW = _os.environ.get("PREVIEW", "")
ALT = True                                                                     # この曲は最初からオルタナ（人間の指示）
BPM = 98

S = Song("99", "u16-24-crown", "ブリキの戴冠式（仮）", "Tin Coronation", BPM, 4, "F", "major", "眠れない辞書の曲調のオルタナの歌もの（98・ヘ長調→変ト長調）")
NT.setup(S)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3

FL = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]
def tr_chord(ch, n):
    def one(x):
        m = _re.match(r"([A-G][b#]?)(.*)", x); return FL[(PCX[m[1]] + n) % 12] + m[2]
    return "/".join(one(x) for x in ch.split("/"))
def tr_note(s, n): return " ".join(x if x.startswith("R") else N(midi(x.split(":")[0]) + n) + ":" + ":".join(x.split(":")[1:]) for x in s.split())

INTRO = ["F", "F", "Gm7/F", "F", "Bbmaj7", "C/Bb", "Ebmaj7", "C7sus4"]
AC = ["F", "Gm7/F", "Bbmaj7/F", "F", "Dm7", "Am7", "Bbmaj7", "C7sus4", "F", "Gm7/F", "Bbmaj7/F", "F", "Dm7", "Am7", "Gm7", "C7sus4"]
BC = ["Bbmaj7", "C/Bb", "Am7", "D7", "Gm7", "A7/C#", "Dm7", "Eb6"]
CHO = ["F", "C/E", "Ebmaj7", "Bb/D", "Dbmaj7", "C7sus4", "Dm7", "Gm7", "F", "C/E", "Ebmaj7", "Bb/D", "Gm7", "Am7", "Bbmaj7", "C7sus4"]
QUIET = ["Dm7", "Bbmaj7", "F/A", "Gm7", "Bbmaj7", "C7sus4", "Ebmaj7", "Db7sus4"]
UP = 1                                                                         # ラスサビは半音上（歌の高い所が重音テトの上限 F#5 におさまるように）
CH = {"前奏": INTRO, "A1": AC, "B1": BC, "サビ1": CHO, "間奏": CHO[:8], "A2": AC[8:], "B2": BC, "サビ2": CHO, "静けさ": QUIET,
      "ラスサビ": [tr_chord(c, UP) for c in CHO[:15]] + ["Gb"], "終わり": ["Gbadd9", "Gbadd9", "Gbadd9", "Gb"]}
if PREVIEW: CH = {k: v for k, v in CH.items() if k in PREVIEW.split(",")}
KIND = {"前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "A2": "verse", "B2": "pre", "サビ2": "chorus",
        "静けさ": "bridge", "ラスサビ": "chorus", "終わり": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
def up_of(b): return UP if S.scene_of(b)[0] in ("ラスサビ", "終わり") else 0
def scl(b): return {(p + up_of(b)) % 12 for p in (5, 7, 9, 10, 0, 2, 4)}

# ================= 旋律 =================
# リズムの型（場面ごとに性格を分ける）: A は話すように 8分で（拍の裏から入る）、B は行進の付点、サビは休んでから入り最後をのばす、静けさはゆっくり
TA = {6: ["R:0.5 x:0.5 x:0.5 x:0.5 x:1 x:1", "x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:1.5"],
      7: ["R:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.25 x:0.25 x:1", "x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:1", "R:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5 x:1"],
      8: ["x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5", "x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:1"],
      9: ["x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.25 x:0.25 x:0.5 x:0.5"]}
TB = {7: ["x:0.75 x:0.25 x:0.75 x:0.25 x:0.5 x:0.5 x:1"], 8: ["x:0.75 x:0.25 x:0.75 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5", "x:0.75 x:0.25 x:0.5 x:0.5 x:0.75 x:0.25 x:0.5 x:0.5"]}
TC = {7: ["R:1 x:0.25 x:0.25 x:0.5 x:0.5 x:0.25 x:0.25 x:1", "R:0.5 x:0.5 x:0.5 x:0.5 x:0.25 x:0.25 x:0.5 x:1"],
      8: ["R:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:0.25 x:0.25 x:1", "x:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5 x:1"],
      9: ["x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:0.25 x:0.25 x:0.5 x:1"]}
TQ = {5: ["x:1 x:0.5 x:0.5 x:1 x:1"], 6: ["x:0.5 x:0.5 x:1 x:0.5 x:0.5 x:1"], 7: ["x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:1"]}
TE = {9: ["x:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:0.25 x:0.25 x:0.5 x:1"]}
def line(pitches, k, T):
    ps = pitches.split(); t = T[len(ps)]; tmpl = t[k % len(t)].split(); it = iter(ps); out = []
    for x in tmpl:
        a, d = x.split(":"); out.append(f"{next(it) if a == 'x' else 'R'}:{d}")
    return " ".join(out)
def mel(rows, T, seed=0): return [line(p, k + seed, T) for k, p in enumerate(rows)]
P_A1 = ["C4 C4 D4 F4 F4 E4 F4", "A4 G4 F4 G4 A4 Bb4 C5", "D4 D4 F4 A4 G4 F4 E4", "E4 F4 G4 A4 Bb4 A4 G4",
        "C4 D4 F4 F4 A4 G4 F4", "A4 A4 C5 A4 G4 F4 G4 A4", "Bb4 A4 G4 F4 G4 A4 Bb4 C5", "A4 G4 F4 E4 D4 E4 F4",
        "F4 F4 A4 C5 Bb4 A4 G4 F4", "G4 A4 Bb4 A4 G4 E4 C4", "C4 D4 F4 A4 A4 G4 A4 Bb4", "C5 C5 A4 F4 G4 A4 Bb4 A4 F4",
        "D4 F4 A4 G4 F4 E4 D4", "E4 G4 Bb4 A4 G4 F4 E4 C4", "F4 A4 C5 D5 C5 A4 G4", "A4 G4 E4 C4 E4 G4"]
P_A2 = ["F4 F4 A4 C5 C5 Bb4 A4 G4", "Bb4 A4 G4 F4 G4 A4 F4", "D4 F4 A4 Bb4 A4 G4 F4", "E4 E4 G4 Bb4 A4 G4 F4 E4",
        "D4 D4 F4 A4 G4 F4 E4", "A4 A4 G4 F4 E4 F4 G4 A4", "Bb4 Bb4 A4 G4 F4 G4 A4 Bb4", "C5 Bb4 A4 G4 E4 F4 G4"]
P_B1 = ["F4 F4 Bb4 A4 Bb4 C5 D5", "E4 E4 G4 C5 Bb4 A4 G4", "A4 A4 C5 E5 D5 C5 A4 G4", "F#4 A4 C5 D5 C5 A4 F#4",
        "G4 G4 Bb4 D5 C5 Bb4 A4 G4", "C#5 C#5 E5 C#5 A4 G4 E4 A4", "D5 D5 C5 A4 F4 A4 C5 D5", "Eb5 D5 C5 Bb4 G4 Bb4 C5"]
P_B2 = ["F4 Bb4 A4 G4 A4 Bb4 D5", "E4 G4 C5 Bb4 A4 G4 E4 G4", "A4 C5 E5 D5 C5 A4 G4", "F#4 A4 C5 Bb4 A4 F#4",
        "G4 Bb4 D5 C5 Bb4 A4 G4", "C#5 E5 D5 C#5 A4 G4 E4 C#5 E5", "D5 C5 A4 F4 A4 C5 D5", "Eb5 D5 C5 Bb4 G4 Bb4 C5"]
P_C = ["A4 A4 C5 F5 E5 D5 C5 A4 C5", "C5 D5 E5 D5 C5 G4 C5", "Bb4 Bb4 G4 Bb4 D5 C5 Bb4", "F4 Bb4 D5 F5 D5 C5 Bb4",
       "Ab4 Ab4 F4 Ab4 C5 Db5 C5", "C5 Bb4 G4 F4 G4 Bb4 C5", "A4 A4 C5 D5 F5 E5 D5 C5", "D5 C5 A4 Bb4 G4 E4 F4",
       "C5 C5 F5 E5 D5 C5 A4", "G4 C5 E5 D5 C5 G4 E4", "Eb5 D5 Bb4 G4 Bb4 C5 D5", "F5 D5 Bb4 F4 Bb4 C5 D5",
       "D5 D5 Bb4 G4 A4 Bb4 D5", "E5 E5 C5 A4 G4 A4 C5", "D5 D5 C5 Bb4 A4 Bb4 C5 D5", "E5 D5 C5 Bb4 A4 G4 C5"]
P_Q = ["A4 A4 F4 A4 D5 C5", "Bb4 A4 F4 D4 F4", "C4 F4 A4 C5 A4 G4 F4", "G4 Bb4 D5 C5 Bb4 A4 G4"]
P_LAST_END = "F5 E5 D5 C5 A4 Bb4 F5"                                          # ラスサビの最後の「ほんものになる」: いちばん高い所でのばす（半音上で G♭5）
P_ACA = "C5 C5 A4 G4 F4 G4 A4 G4 F4"                                            # 伴奏なしの1行（変ト長調で歌う）
# 鐘のモチーフ（5つの音・自作）
BELL = ["F5:1%110 C6:0.5%85 A5:0.5%90 Bb5:1%100 F5:1%95", "A5:1%105 G5:0.5%85 C6:0.5%95 F6:2%100"]
MEL = {"前奏": ["R:4"] * 8, "A1": mel(P_A1, TA), "B1": mel(P_B1, TB), "サビ1": mel(P_C, TC), "間奏": ["R:4"] * 8,
       "A2": mel(P_A2, TA, 1), "B2": None, "サビ2": mel(P_C, TC, 1),
       "静けさ": mel(P_Q, TQ) + ["R:4"] * 4, "ラスサビ": [tr_note(x, UP) for x in mel(P_C[:15] + [P_LAST_END], TC, 1)], "終わり": ["R:4"] * 3 + [tr_note(line(P_ACA, 0, TE), UP)]}
TB2 = {6: ["x:0.75 x:0.25 x:1 x:0.5 x:0.5 x:1"], 7: TB[7] + ["x:0.75 x:0.25 x:0.5 x:0.5 x:0.75 x:0.25 x:1"], 8: TB[8], 9: ["x:0.75 x:0.25 x:0.5 x:0.5 x:0.5 x:0.25 x:0.25 x:0.5 x:0.5"]}
MEL["B2"] = mel(P_B2, TB2, 1)
MEL = {k: v for k, v in MEL.items() if k in CH}
for _k, _v in MEL.items():
    assert len(_v) == len(CH[_k]), (_k, len(_v), len(CH[_k]))
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1].split("%")[0]) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)
_all = [midi(x.split(":")[0]) for v in MEL.values() for l in v for x in l.split() if not x.startswith("R")]
assert 57 <= min(_all) and max(_all) <= 78, (min(_all), max(_all))

CHO_A = ["ふたりきりのくにに", "よあけがおりる", "いしころさえも", "みがけばほしだ", "だれもしらない", "かんむりでいい", "あなたがわらえば", "ほんものになる"]
CHO_B = ["かぜにひろがる", "はたをみあげて", "ふたりでいれば", "どこでもしろだ", "かなしいひにも", "かねはなるから", "あなたがわらえば", "ほんものになる"]
LYR = {"A1": ["がれきのおかに", "はたをたてよう", "さびたいすでも", "きょうからぎょくざ", "ちずのはしまで", "たからをさがして", "おなかがすいたら", "あたたかいへや",
              "けらいはひとりで", "じゅうぶんなのだ", "それならわたしは", "せんにんぶんのおう", "かぜのにおいで", "あしたをうらなう", "ふたりのくにの", "はじまりのひ"],
       "B1": ["かぜがわらえば", "かねをならして", "こぼれたひかりを", "ひろいあつめる", "こわくないふりは", "おうさまのしごと", "となりでうなずく", "わたしのしごと"],
       "サビ1": CHO_A + CHO_B, "サビ2": CHO_A + CHO_B,
       "A2": ["おもたいとびらの", "むこうのたから", "はんぶんこして", "わけるのがおきて", "きんのさじより", "あたたかいすうぷ", "それがこのくにの", "いちばんのとみ"],
       "B2": ["とおいとうから", "だれかがよんでも", "このはただけは", "おろさないで", "なきたいよるは", "かんむりをはずして", "ただのなまえで", "よんでいいから"],
       "静けさ": ["かねがひとつ", "なるたびに", "あなたのくには", "すこしひろがる"],
       "ラスサビ": ["ふたりきりのくにに", "はるがきたなら", "まよいごたちも", "むかえにゆこう"] + CHO_A[4:] + CHO_B,
       "終わり": ["ここがふたりのくに"]}
def lyr_bars(n):                                                               # 歌のある小節（休みの小節を飛ばす）
    return [j for j, l in enumerate(MEL[n]) if l != "R:4"]
BAD = []
for _k, _v in LYR.items():
    if _k not in MEL: continue
    bars = lyr_bars(_k); assert len(bars) == len(_v), (_k, len(bars), len(_v))
    for w, j in zip(_v, bars):
        if len(morae(w)) != sum(1 for x in MEL[_k][j].split() if not x.startswith("R")): BAD.append((_k, j, w, len(morae(w))))
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
assert not any(("ぶりき" in w or "たいかん" in w) for v in LYR.values() for w in v)
# チャイムが歌う小節（右へ）
CHIME = {"A1": {4, 5, 6, 7, 8, 9}, "B1": {6, 7}, "サビ1": {7, 15}, "サビ2": {7, 15}, "A2": {4, 5}, "B2": {4, 5, 6, 7}, "ラスサビ": {7}}
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)

def phrase(s, mode):
    out = []; pos = 0.0; first = True
    for x in s.split():
        m = _re.match(r"^([A-G][#b]?\d|R):([0-9.]+)(%\d+)?([!,_]?)$", x)
        if not m: out.append(x); continue
        n, L, vel, mk = m[1], float(m[2]), m[3] or "", m[4]
        if n == "R": out.append(x); pos += L; continue
        on = abs(pos - round(pos)) < 1e-6
        if mode == "chorus" and (first or L >= 1.5): mk = "!"
        elif mode == "soft" and not on: mk = mk or ","
        out.append(f"{n}:{m[2]}{vel}{mk}"); pos += L; first = False
    return " ".join(out)
MODE = {"verse": "soft", "pre": "soft", "chorus": "chorus", "intro": "fan", "solo": "fan", "bridge": "soft", "outro": "soft"}

# ================= 楽器（辞書の音色＋チャイムの鐘＋オルタナの歪み） =================
LEAD = NT.lead(S, lp=4800, bright=0.4)
KL, KR = NT.piano(S)
PAD = NT.pad(S)
BASS = NT.bass(S)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 2241), G2.Strummer(GR, S, 2242)
GT3_FX = [{"type": "eq", "low": 0, "mid": -2.5, "midHz": 300, "high": 0}, {"type": "eq", "low": 0, "mid": 1.5, "midHz": 1000, "high": -1.5},
          {"type": "peq", "freq": 3200, "gain": -2.5, "q": 1.4}, {"type": "hshelf", "freq": 5500, "gain": -3}, {"type": "filter", "kind": "lowpass", "freq": 6500, "q": 0.6}]
DGL, DGR = NT.guitars(S, sample=3, gainDb=-9, drive=0.22, fx=GT3_FX)
DL, DR_ = G2.Strummer(DGL, S, 2245), G2.Strummer(DGR, S, 2246)
SPACE = lambda mix, size, hp=140: [{"type": "filter", "kind": "highpass", "freq": hp, "q": 0.6}, {"type": "plate", "mix": mix, "size": size, "tone": -0.2, "predelay": 30, "lowcut": 400}, {"type": "widen", "mix": 0.8}]
BEL = S.track("チャイムの鐘（シンセの鐘）", "keys", patch="kfbProMallet", volume=0.05, pan=0.1, reverb=0.45, fx=SPACE(0.45, 3.4, 300) + [{"type": "hshelf", "freq": 6500, "gain": -3}])
BEL0 = S.track("チャイムの鐘（前奏の3回）", "keys", patch="kfbProMallet", volume=0.13, pan=0.0, reverb=0.5, fx=SPACE(0.5, 3.8, 250) + [{"type": "hshelf", "freq": 6500, "gain": -3}])
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.018, pan=0, reverb=0.3)
def simple(ch):
    m = _re.match(r"([A-G][b#]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def dist(b, pl, pr):
    c = simple(S.chords[b]); shp = G2.low_shape(c, with_third=False)
    if pl: DL.bar(b, pl, shp, feel=16)
    if pr: DR_.bar(b, pr, shp, feel=16)
ST_ROCK = ("D-D-D-D-D-D-D-D-", "D-D-D-D-D-D-D-Du")
ST_LONG = ("D-------D-------", "D-------D---D---")
def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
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
    ok = {pc for pc in scl(b) if pc in cp or not any((pc - c) % 12 in (1, 11) for c in cp)} | cp | {r % 12}
    L = [m for m in range(r - 12, r + 25) if m % 12 in ok]; z = L.index(r)
    st = steps.split(); n = pat.count("x") + pat.count("X")
    seq = [L[z - 1] if x == "a" else L[z + int(x)] for x in (st * 16)[:n]]
    it = iter(seq); BASS.bar(b, grid(pat, lambda i: next(it)))
def kl(b, kind):
    r = bnote(b, 43); f = r + 7
    KL.bar(b, {"long": f"{N(r)}:4", "half": f"{N(r)}:2 {N(f)}:2", "walk": f"{N(r)}:1.5 {N(f)}:0.5 {N(r + 12)}:1 {N(f)}:1"}[kind])
ST_8 = ("D-u-D-u-D-u-D-u-", "D-u-D---D-u-D-u-")
ST_SP = ("D-------D-u-----", "D---D-------D-u-")
ARP = ("0-2-4-1-3-4-2-1-", "0---2-4-3-1---4-", "1-3-0-2-4---3-2-")             # A のアルペジオ（上下になぞるだけにしない）
BA = (("x-----x---x-----", "0 4 0"), ("x-------x-x---x-", "0 0 2 4"))
BB = (("x--x--x---x--x--", "0 0 4 0 2"), ("x--x--x-x-x-x---", "0 0 4 0 2 4"))     # B: ベースも付点の行進
BCH = (("x-x-x-x-x-x-x-x-", "0 0 0 0 0 0 4 2"), ("x-x-x-x-x-x-x-x-", "0 0 0 0 4 4 2 a"))   # サビ: 8分で前へ押す（オルタナ）
LIB = Library(seed=2240)
DR = {}
def fitd(name, n, kind, **c):
    if name not in CH: return
    try: DR[name] = LIB.fit(n, kind=kind, bpm=BPM, sources=["GMD"], **c)
    except Exception: DR[name] = LIB.fit(n, kind=kind, bpm=BPM, **c)
fitd("A1", 16, "verse", dynamics="soft"); fitd("A2", 8, "verse", need_ride=True); fitd("B1", 8, "pre"); fitd("B2", 8, "pre")
fitd("サビ1", 16, "chorus", need_ride=True); fitd("サビ2", 16, "chorus", need_ride=True); fitd("ラスサビ", 16, "chorus", dynamics="hard", need_ride=True); fitd("間奏", 8, "chorus")
MARCH = [dict(k="X.......X.......", s="X..x..x.X..x..x.", h="x.x.x.x.x.x.x.x.", t=NO, c=NO), dict(k="X.......X...X...", s="X..x..x.X..xX.xx", h="x.x.x.x.x.x.x.x.", t=NO, c=NO)]
def crash(bar): return {**bar, "c": "c" + bar["c"][1:]}
def bell(b, i):
    BEL.bar(b, tr_note(BELL[i % 2], up_of(b)))

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if VOCAL and n in LYR and ln != "R:4":
        V.bar(b, ln); LY.bar(b, ln, LYR[n][lyr_bars(n).index(i)])
    elif ln != "R:4":
        LEAD.bar(b, phrase(ln, MODE[kd]))
    if n in DR: put_bar(D, b, DR[n][i])
    if n == "前奏":                                         # 鐘が3回 → 辞書のアルペジオが鐘の音から → スネアのロールで、ベースとドラム
        if i < 2:                                           # v2: 鐘だけだと前奏の最初が -15dB・すき間に「サー」→ 大きい鐘（前奏用）と、低い広がり・ピアノの低い音を下に敷く
            BEL0.bar(b, ["F5:2%115 F5:2%100", "F5:2%110 C5:2%90"][i]); held(PAD, b, 57, "?:4"); KL.bar(b, "F2:4")
        elif i < 4: bell(b, i); SR.arp(b, ARP[i % 3], sh_open(b)); held(PAD, b, 62, "?:4") if i == 3 else None
        else:
            j = i - 4; bell(b, j); SR.arp(b, ARP[j % 3], sh_open(b)); SL.arp(b, ARP[(j + 1) % 3], sh_open(b)); held(PAD, b, 64, "?:4"); bline(b, *BA[j % 2]); kl(b, "half")
            dist(b, *ST_LONG) if j >= 2 else None
            put_bar(D, b, [crash(dict(k="X.......X.......", s="....X.......X...", h=NO, t=NO, c="r...r...r...r...")), dict(k="X.......X.X.....", s="....X.......X...", h=NO, t=NO, c="r...r...r...r..."),
                           dict(k="X.......X.......", s="....X.......X...", h=NO, t=NO, c="r.r.r.r.r.r.r.r."), dict(k="X.......X.......", s="....X...X.X.XXXX", h=NO, t="..........1.2...", c="r.r.r.r.........")][j])
        if i == 3: put_bar(D, b, dict(k=NO, s="....x.x.xxxxXXXX", h=NO, t=NO, c=NO)); RIS.bar(b, "C5:4")
    elif n in ("A1", "A2"):                                 # 引いて近い: 辞書のクリーンのアルペジオ。ベースはまばら。行の終わりに鐘がひとつ
        SR.arp(b, ARP[i % 3], sh_open(b)); bline(b, *BA[i % 2]); kl(b, "long" if n == "A1" and i < 8 else "half")
        if (n == "A1" and i >= 8) or n == "A2": SL.arp(b, ARP[(i + 1) % 3], sh_open(b)); held(PAD, b, 64, "?:4")
        if i % 4 == 3: BEL.bar(b, "R:3 " + N(midi("F5") + 0) + ":1%80" if simple(S.chords[b]) in ("F", "C", "Csus4") else "R:3 C6:1%75")
    elif n in ("B1", "B2"):                                 # 行進: スネアの付点 → 後半は歪みがのばしで入ってためる
        strum(b, ST_SP[i % 2] if i < 4 else ST_8[i % 2], ST_8[(i + 1) % 2] if i >= 4 else None); bline(b, *BB[i % 2]); kl(b, "half"); held(PAD, b, 64, "?:4")
        if i < 6: put_bar(D, b, MARCH[i % 2])
        if i >= 4: dist(b, *ST_LONG)
        if i == L - 2: RIS.bar(b, "C5:8")
    elif n in ("サビ1", "サビ2", "ラスサビ"):                    # 轟: 歪んだギターの8分・ベースの8分・ライド。辞書のクリーンは上で鳴りつづける
        strum(b, ST_8[i % 2], ST_8[(i + 1) % 2]); bline(b, *BCH[i % 2]); kl(b, "half"); held(PAD, b, 66, "?:4"); held(KR, b, 67, "R:0.5 ?:1, R:0.5 ?:2,")
        dist(b, ST_ROCK[i % 2], ST_ROCK[(i + 1) % 2])
        if i == 0 or i == 8: put_bar(D, b, crash(DR[n][i]))
        if i % 8 == 7: bell(b, 1)
    elif n == "間奏":                                        # 宝さがし: 鐘のモチーフをリードが受けつぐ（歪みの上で）
        LEAD.bar(b, phrase(["F5:1%110 C6:0.5%85 A5:0.5%90 Bb5:1%100 F5:1%95", "E5:1 G5:0.5 C6:0.5 Bb5:1 G5:1", "G5:1 Eb6:0.5 Bb5:0.5 C6:1 G5:1", "F5:0.5 D5:0.5 F5:0.5 Bb5:0.5 D6:2",
                               "Ab5:1 F5:0.5 Ab5:0.5 C6:1 Db6:1", "C6:1.5 Bb5:0.5 G5:1 F5:1", "A5:0.5 C6:0.5 D6:0.5 F6:0.5 E6:1 D6:1", "D6:1 C6:0.5 Bb5:0.5 G5:2"][i], "fan"))
        strum(b, ST_8[i % 2], ST_8[(i + 1) % 2]); bline(b, *BCH[i % 2]); kl(b, "half"); held(PAD, b, 64, "?:4"); dist(b, ST_ROCK[i % 2], ST_ROCK[(i + 1) % 2])
        if i == 0: put_bar(D, b, crash(DR[n][0]))
    elif n == "静けさ":                                      # 冠を外す: 音の種類を減らす（歌・鐘・広がり・ピアノの低い音）→ 後半で登って転調へ
        if i < 4:
            held(PAD, b, 60, "?:4"); KL.bar(b, f"{N(bnote(b, 43))}:4") if i >= 2 else None
            if i % 2 == 1: BEL.bar(b, "R:2 F5:2%70" if i == 1 else "R:2 D5:2%70")
        else:
            j = i - 4; held(PAD, b, 64, "?:4"); bline(b, *BB[j % 2]); kl(b, "half"); bell(b, j)
            strum(b, ST_SP[j % 2], ST_8[j % 2] if j >= 2 else None); dist(b, *ST_LONG) if j >= 1 else None
            put_bar(D, b, [dict(k="X.......X.......", s=NO, h="x...x...x...x...", t=NO, c=NO), dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.x.x.x.x.", t=NO, c=NO),
                           dict(k="X...X...X...X...", s="..X...X...X...X.", h="x.x.x.x.x.x.x.x.", t=NO, c=NO), dict(k="X...X...X...X...", s="X.X.X.X.XXXXXXXX", h=NO, t="........1.2.3.4.", c=NO)][j])
            if j == 2: RIS.bar(b, "C5:8")
    elif n == "終わり":                                     # 全員がのばして止まる → 鐘が1回 → ふたりの声だけ
        if i == 0:
            put_bar(D, b, dict(k="X...............", s="X...............", h=NO, t=NO, c="c..............."))
            held(PAD, b, 66, "?:8"); KL.bar(b, f"{N(bnote(b, 43))}:8"); BASS.bar(b, f"{N(bnote(b, 33))}:8")
            strum(b, "D---------------", "D---------------"); dist(b, "D---------------", "D---------------")
        if i == 2: BEL.bar(b, tr_note("F5:4%100", UP))
for _st in (SL, SR, DL, DR_): _st.end(min(S.nb, (_st.last or 0) + 1))
S.desc = ("仮: 眠れない辞書の曲調の NIKKE の曲の14曲め（クラウン＆チャイム）。辞書を主体にしたオルタナ。98・ヘ長調 → ラスサビで半音上の変ト長調。"
          "鐘が3回鳴って辞書のアルペジオが入り、スネアのロールでそろう。A はクリーンで静かに、B は行進のスネア、サビで歪んだギターが入って爆発。"
          "サビの和音はベースが半音ずつ下がる自作の並び。間奏は鐘のモチーフをリードが受けつぐ。最後は全員がのばして止まり、鐘のあと、ふたりの声だけで1行。自作")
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
for _st in (SL, SR, DL, DR_): _vel_safe(_st, js)
save(path, js)
FG = {"前奏": 2.4, "A1": 2.4, "B1": 2.1, "サビ1": 1.8, "間奏": 1.9, "A2": 2.2, "B2": 2.1, "サビ2": 1.85, "静けさ": 2.4, "ラスサビ": 1.9, "終わり": 2.2}
FG = {k: v for k, v in FG.items() if k in CH}
FG.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("FG", "").split(",") if "=" in x)})
final_gain(path, FG)
if not PREVIEW: scene_gain(path, S, {"A1": 0.86, "A2": 0.9, "サビ1": 1.15, "サビ2": 1.18, "ラスサビ": 1.25}, only=lambda p: "主役" not in p["role"])
js = load(path)                                                                    # 主役と広がりも空間系に（エコーは外す）
for p_ in js["parts"]:
    r = p_.get("role", "")
    if r.startswith("主役"):
        p_["fx"] = [f for f in p_.get("fx", []) if f.get("type") not in ("pingpong", "delay")] + [{"type": "plate", "mix": 0.28, "size": 2.6, "tone": -0.25, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": 0.5}]
    elif "うしろの広がり" in r:
        p_["fx"] = p_.get("fx", []) + [{"type": "plate", "mix": 0.35, "size": 3.2, "tone": -0.3, "predelay": 15, "lowcut": 250}, {"type": "widen", "mix": 0.75}]
save(path, js)
js = load(path)                                                                    # 前奏の最初（鐘だけ）が小さくなりすぎないように
if SC[0] == "前奏":
    for p_ in js["parts"]:
        g = list(p_.get("barGain", [1] * S.nb)) + [1] * S.nb
        for k, f in enumerate((2.0, 2.0, 1.7, 1.5)): g[k] = round(g[k] * f, 4)
        p_["barGain"] = g[:S.nb]
    save(path, js)
js = load(path); drum_center(js); js["human"] = 0.35; js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0; js["diGuitar"] = "emily"
MIXDB = {"指弾き": -4.0, "ピアノ": 0.0, "ギター": -1.5, "主役": 3.0, "うしろ": -1.0, "上がっていく": -0.4, "チャイムの鐘": 2.0}
if VOCAL:
    for _k in ("ギター", "ピアノ", "うしろ"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
save(path, js)
if VOCAL and not PREVIEW:                                                          # 調声（パンくずの星座と同じ声）: 王の行は胸を張って頭を強く、家来の答えは短く軽く、サビは高く広く
    from vt3x_lib import backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony
    backing(path, 0.9)
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        on = abs(x["pos"] % 1) < 1e-6
        if k == "verse":
            if x["head"]: mk += "/"
            elif L_ <= 0.5 and not on: mk += "?"
            if x["tail"] and L_ >= 1: mk += "~"
        elif k == "pre":
            if on and L_ >= 0.75: mk += "!"                                    # 行進の付点の頭をはっきり
            if L_ >= 1: mk += "~"
        elif k == "chorus":
            if x["head"]: mk += "!/"
            elif up and x["midi"] >= x["prev"] + 4: mk += "/"
            if L_ >= 1: mk += "~"
        elif k in ("bridge", "outro"):
            if L_ <= 0.6: mk += "?"
            if x["tail"] and L_ >= 1: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 10, "pre": 12, "chorus": 18, "bridge": 10, "outro": 8, "intro": 10, "solo": 8},
                 scoop=0.18, slash=0.45, vib_min_beats=1.5, vib_start=0.45, auto=0.4, breaths=0.0, head_fade=0.05)
    base = {"verse": -0.1, "pre": 0.0, "chorus": 0.16, "bridge": -0.24, "outro": -0.12}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base or n_ not in LYR: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.18 if k_ in ("pre", "bridge") else 0.06)
            dyn += [[st, base[k_] + lift - 0.06], [st + 3, base[k_] + lift + 0.06], [st + 7.5, base[k_] + lift]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn
    js["vocalDouble"] = [{"from": b0 * S.beats, "to": (b0 + L_) * S.beats, "amount": 0.28} for n_, b0, L_, k_ in S.scenes if k_ == "chorus" and n_ in LYR]
    save(path, js)
    voice_by_scene(path, S, {}, default="cute")
    harmony(path, S, [("サビ2", 0, 16, Key("F", "major", 4)), ("ラスサビ", 0, 16, Key("Gb", "major", 4))], steps=2, vol=0.22)   # チャイムが3度下でハモる
    sing_ends(path, S, human=0.6)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    import copy as _copy
    from vt3x_lib import TETO_VOICES
    main = js["vocals"][0]; LAYERS = [(main, 0.0)]
    for v_, vol_, off_, rate_, hp_ in (("clear", 0.36, -0.18, 5.4, 0.85), ("whisper", 0.3, 0.18, 5.9, 0.95)):    # パンくずの星座と同じ3つ重ね
        lay = _copy.deepcopy(main); lay.update(_copy.deepcopy(TETO_VOICES[v_])); lay.update({"volume": vol_, "vibratoRate": rate_, "humanPitch": hp_, "breaths": 0.0, "reverb": 0.3})
        LAYERS.append((lay, off_))
    print("  声の重ね: キュート（本線）＋クリア 0.36（左寄り）＋ウィスパー 0.3（右寄り）")
    spans = []                                                                     # チャイムの行は右へ（声の種類は同じ。左右だけ分ける）
    for nm_, bars in CHIME.items():
        if nm_ in CH:
            b0 = S.sc(nm_)[0]; spans += [((b0 + k) * S.beats, (b0 + k + 1) * S.beats) for k in bars]
    def side_of(t): return "R" if any(a - 1e-6 <= t < b_ - 1e-6 for a, b_ in spans) else "C"
    new = []
    for src, off in LAYERS:
        toks = {"C": [], "R": []}; t = 0.0
        for tok in src["notes"].split():
            L_ = float(tok.split(":")[1]); sd = side_of(t) if not tok.startswith("R") else None
            for k_ in toks: toks[k_].append(tok if (sd == k_) else f"R:{L_:g}")
            t += L_
        vC = src if src is main else _copy.deepcopy(src); vR = _copy.deepcopy(src)
        vC.update(notes=" ".join(toks["C"]), pan=off); vR.update(notes=" ".join(toks["R"]), pan=0.42 + off * 0.5)
        new += ([] if src is main else [vC]) + [vR]
    js["vocals"] += new
    print(f"  チャイムの行を右へ: 3つの声それぞれ（{len(new) + 1} 本）")
    def cut(notes, a, b_, keep):
        out = []; t = 0.0
        for tok in notes.split():
            L_ = float(tok.split(":")[1]); inside = a - 1e-6 <= t < b_ - 1e-6
            out.append(tok if (inside == keep or tok.startswith("R")) else f"R:{L_:g}"); t += L_
        return " ".join(out)
    if "静けさ" in CH:                                                            # 静けさ（冠を外す）: 遠くから呼ぶ声（パンくずの星座と同じ FX）
        q0 = S.sc("静けさ")[0] * S.beats; q1 = q0 + 4 * S.beats
        far = _copy.deepcopy(main); far["notes"] = cut(main["notes"], q0, q1, True)
        far.update({"eq": [["hp", 380, 0.7, 0], ["peak", 1500, 1.0, 5], ["hshelf", 4500, 0.7, -10]], "reverb": 0.42, "volume": 0.95, "pan": 0.0})
        for v in js["vocals"]: v["notes"] = cut(v["notes"], q0, q1, False)
        js["vocals"].append(far)
    low = _copy.deepcopy(main); low.update(_copy.deepcopy(TETO_VOICES["cool"]))
    rngs = [(b0 * S.beats, (b0 + L_) * S.beats) for n_, b0, L_, k_ in S.scenes if k_ == "chorus"]
    out = []; t = 0.0
    for tok in main["notes"].split():
        m = _re.match(r"^([A-G][b#]?)(-?\d)([^:]*):([0-9.]+):(.+)$", tok); L_ = float(tok.split(":")[1])
        if m and any(a - 1e-6 <= t < b_ for a, b_ in rngs): out.append(f"{m.group(1)}{int(m.group(2)) - 1}{m.group(3).replace('/', '').replace('!', '')}:{m.group(4)}:{m.group(5)}")
        else: out.append(f"R:{L_:g}")
        t += L_
    low.update({"notes": " ".join(out), "volume": 0.2, "pan": 0.0, "reverb": 0.35, "vibrato": 10, "vibratoMap": [], "dynamics": []})
    js["vocals"].append(low); main["reverb"] = 0.32
    print("  声の FX: 静けさの前半は遠くから呼ぶ声・サビは1オクターブ下の声を重ねる・本線の残響を深く")
    save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
