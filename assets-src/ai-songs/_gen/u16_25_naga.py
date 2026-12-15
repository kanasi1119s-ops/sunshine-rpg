# U16-25「放課後のポケット」（仮）— 2026-12-13 人間「眠らない辞書をに似た曲を、NIKKEバージョンで作りましょう。…各キャラクター事に作りましょう。」
#   → 15曲め（ナガ）。2026-12-16 歌詞と表を見せ、人間「1で新しいミックスダウン。声は3重 ミックスダウン」
#   （1 = 辞書の曲調のまま。ミックスは新しいミックス（tools/vt3/mix_engine.py）。声はパンくずの星座と同じ3つ重ね）
#   忘れ物の多いティアのお世話係で、「大人っぽい」と言われるのが大きらいなナガ。大人なんかにならないで、子どものまま強くなる。
# 眠れない辞書の曲調: 歌もののポップロック・まっすぐな8分・辞書の音色（nikke_tone）。102・イ長調。
# この曲だけのもの: ①声だけで始まる（サビの頭の1行）②「忘れ物のフレーズ」… 前奏と間奏のリードは最後の1音を鳴らさない。
#   ラスサビの最後にやっとその1音を鳴らす（忘れ物を届ける）③終わりは楽器が1つずつ抜け、歌は「ままで」で止まり、主の和音に戻らず IV で終わる
# 和音（自作）: サビに C#7 ではなく E/G#・A7/E・Dm6（借りた和音）・Cmaj7（♭III の驚き）。王道進行（IV-V-iii-vi）と 50 年代進行は使わない。
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
import nikke_tone as NT
VOCAL = _os.environ.get("VB_VOCAL") == "1"
PREVIEW = _os.environ.get("PREVIEW", "")
BPM = 102

S = Song("99", "u16-25-naga", "放課後のポケット（仮）", "After-School Pocket", BPM, 4, "A", "major", "眠れない辞書の曲調の歌もの（102・イ長調）")
NT.setup(S)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3

INTRO = ["A", "A", "A", "C#m7", "Dmaj7", "Dm6", "A/C#", "E7sus4"]
AC = ["A", "Amaj7/G#", "F#m7", "F#m7/E", "Dmaj7", "Dm6", "A/C#", "Bm7", "A", "Amaj7/G#", "F#m7", "E7sus4"]
BC = ["Dmaj7", "C#m7", "Bm7", "A/C#", "Dmaj7", "E/D", "F#m7", "E7sus4"]
CHO = ["A", "E/G#", "F#m7", "A7/E", "Dmaj7", "Dm6", "C#m7", "F#7", "Bm7", "E/D", "C#m7", "F#m7", "Bm7", "Cmaj7", "Dmaj7", "E7sus4"]
QUIET = ["F#m7", "Dmaj7", "Bm7", "C#m7", "Dmaj7", "E/D", "C#m7", "E7sus4"]
END = ["Dmaj9", "Dmaj9", "Bm9", "Bm9", "Dmaj9", "Dmaj9"]
CH = {"前奏": INTRO, "A1": AC, "B1": BC, "サビ1": CHO, "間奏": CHO[:8], "A2": AC[:8], "B2": QUIET, "サビ2": CHO, "ラスサビ": CHO, "終わり": END}
if PREVIEW: CH = {k: v for k, v in CH.items() if k in PREVIEW.split(",")}
KIND = {"前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "A2": "verse", "B2": "bridge", "サビ2": "chorus", "ラスサビ": "chorus", "終わり": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {9, 11, 1, 2, 4, 6, 8}

# ================= 旋律 =================
TA = {5: ["R:1 x:0.5 x:0.5 x:0.5 x:0.5 x:1"], 6: ["R:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:1", "R:1 x:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:1"],
      7: ["R:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.25 x:0.25 x:1", "R:1 x:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5"],
      8: ["R:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5", "x:0.5 x:0.5 x:0.5 x:0.5 x:0.25 x:0.25 x:0.5 x:1"]}
TB = {6: ["x:0.5 x:0.25 x:0.75 x:0.5 x:1 x:1"], 7: ["x:0.5 x:0.25 x:0.75 x:0.5 x:0.5 x:0.5 x:1", "x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:1 x:1"]}
TC = {3: ["x:1 x:1 x:2"], 5: ["x:1 x:0.5 x:0.5 x:1 x:1"], 6: ["x:0.75 x:0.25 x:0.5 x:0.5 x:1 x:1"],
      7: ["x:0.75 x:0.25 x:0.5 x:0.5 x:0.75 x:0.25 x:1", "x:0.5 x:0.25 x:0.75 x:0.5 x:0.5 x:0.5 x:1"],
      8: ["x:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:0.75 x:0.25 x:1", "x:0.25 x:0.25 x:0.5 x:0.75 x:0.25 x:0.5 x:0.5 x:1"]}   # はずむ（シンコペーション）
TQ = {4: ["x:1.5 x:0.5 x:1 x:1"], 6: ["x:0.5 x:0.5 x:1 x:0.5 x:0.5 x:1"], 7: ["x:0.75 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5 x:1"],
      8: ["x:0.5 x:0.5 x:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:1"], 9: ["x:0.5 x:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5"]}
def line(pitches, k, T):
    ps = pitches.split(); t = T[len(ps)]; tmpl = t[k % len(t)].split(); it = iter(ps); out = []
    for x in tmpl:
        a, d = x.split(":"); out.append(f"{next(it) if a == 'x' else 'R'}:{d}")
    return " ".join(out)
def mel(rows, T, seed=0): return [line(p, k + seed, T) for k, p in enumerate(rows)]
HOOK1, HOOK2 = "C#5 E5 F#5 F#5 E5 C#5 E5", "B4 C#5 E5 F#5 E5 C#5 A4"
P_A1 = ["E4 E4 A4 G#4 A4 B4 C#5", "C#5 B4 A4 G#4 A4 B4 C#5 B4", "A4 A4 F#4 A4 C#5 B4 A4 F#4", "E4 F#4 A4 B4 A4",
        "D5 C#5 D5 C#5 A4", "A4 A4 F4 D4 F4 A4 B4", "C#5 E5 C#5 B4 A4 E4", "D4 F#4 A4 B4 A4 F#4",
        "E4 A4 A4 B4 C#5 B4 A4", "G#4 A4 B4 C#5 E5 C#5 B4", "A4 C#5 E5 F#5 E5 C#5 A4 F#4", "E4 F#4 A4 B4 A4 E4"]
P_B1 = ["F#4 F#4 A4 F#4 E4 D4 F#4", "E4 G#4 B4 B4 G#4 E4 G#4", "A4 B4 D5 D5 C#5 B4 A4", "C#5 E5 C#5 B4 A4 B4 C#5",
        "D5 C#5 D5 E5 F#5 E5 D5", "E5 E5 D5 B4 G#4 B4 E5", "F#5 E5 C#5 A4 C#5 E5 F#5", "E5 E5 D5 B4 A4 B4"]
P_C = [HOOK1, "B4 C#5 E5 F#5 E5 B4 G#4", "A4 C#5 E5 E5 F#5 E5 C#5", "E5 D5 C#5 B4 A4 G4",
       "F#4 A4 D5 C#5 D5 E5 F#5", "F5 E5 D5 B4 A4", "G#4 G#4 B4 C#5 E5 C#5 B4 G#4", "A#4 C#5 E5 F#5 C#5",
       "D5 D5 F#5 E5 D5 B4 A4", "G#4 B4 E5 E5 F#5 E5 D5", "C#5 C#5 B4 C#5 E5 C#5 B4", "A4 C#5 F#5 E5 C#5 A4",
       "B4 B4 D5 F#5 E5 D5 C#5 B4", "G4 C5 E5 D5 C5 B4", "F#5 F#5 E5 D5 C#5 D5 E5", "D5 E5 F#5 E5 D5 B4 A4"]
P_CL = P_C[:5] + ["F5 E5 D5 B4 A4 B4 D5", "G#4 B4 C#5 E5 C#5 B4 G#4", "A#4 C#5 E5 F#5 E5 C#5 F#5"] + P_C[8:]   # ラスサビ（6〜8行めの字数がちがう）
P_A2 = ["A4 C#5 E5 E5 C#5 B4 A4", "B4 C#5 B4 G#4 E4 G#4", "C#5 C#5 A4 C#5 E5 C#5 A4", "B4 C#5 E5 F#5 E5 C#5 B4",
        "A4 A4 D5 C#5 A4 F#4 A4", "B4 A4 F4 A4 D5 B4 A4", "C#5 E5 E5 C#5 B4 A4 C#5", "D5 C#5 B4 A4 F#4 A4 B4"]
P_Q = ["F#4 F#4 A4 C#5 B4 A4 G#4 F#4", "F#4 E4 D4 F#4 A4 F#4 E4", "D4 D4 F#4 B4 A4 F#4 D4", "E4 G#4 B4 G#4 E4 C#4 E4",
       "A4 A4 D5 C#5 B4 A4 F#4 A4 B4", "B4 G#4 E4 G#4", "E4 G#4 B4 C#5 B4 G#4", "A4 B4 C#5 E5 D5 B4 E5"]
MEL = {"前奏": [line(HOOK1, 0, TC), line(HOOK2, 1, TC)] + ["R:4"] * 6, "A1": mel(P_A1, TA), "B1": mel(P_B1, TB), "サビ1": mel(P_C, TC),
       "間奏": ["R:4"] * 8, "A2": mel(P_A2, TA, 1), "B2": mel(P_Q, TQ), "サビ2": mel(P_C, TC, 1), "ラスサビ": mel(P_CL, TC),
       "終わり": [line(HOOK1, 0, TC), "B4:1 C#5:1 E5:2"] + ["R:4"] * 4}
MEL = {k: v for k, v in MEL.items() if k in CH}
for _k, _v in MEL.items():
    assert len(_v) == len(CH[_k]), (_k, len(_v), len(CH[_k]))
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1].split("%")[0]) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)
_all = [midi(x.split(":")[0]) for v in MEL.values() for l in v for x in l.split() if not x.startswith("R")]
assert 57 <= min(_all) and max(_all) <= 78, (min(_all), max(_all))

CHO1 = ["まだせいふくの", "ままでいさせて", "はしればかぜが", "かみをほどく", "わすれものなら", "なんどでも", "わたしがとどけに", "ゆくからさ",
        "きみがわらえば", "きょうがはじまる", "こどものままで", "つよくなれる", "ないしょのはなしも", "かぜにのせて", "まだせいふくの", "ままでいさせて"]
LYR = {"前奏": ["まだせいふくの", "ままでいさせて"],
       "A1": ["けしごむふたつ", "ふでばこにいれて", "はんぶんはきみの", "わすれもの", "ないないと", "ふりむくかおに", "はいどうぞと", "さしだすあさ",
              "おとなみたいと", "いわれるたびに", "ほおをふくらませ", "わらいかえす"],
       "B1": ["えらいねなんて", "いわなくていい", "となりでおなじ", "そらをみてたい", "ちいさなことで", "わらいあえたら", "それでいいでしょ", "ねえそうでしょ"],
       "サビ1": CHO1, "サビ2": CHO1,
       "A2": ["あまいにおいに", "つられたごご", "てちょうのはしに", "りゅうのらくがき", "ねがいごとなら", "ひとつでいいね", "ふたりでおなじ", "ゆめをえがこう"],
       "B2": ["ほんとはわたしも", "ときどきこわい", "ささえるうでが", "ふるえるよるも", "きみがだいじょうぶと", "いうから", "またあしたも", "むかえにゆける"],
       "ラスサビ": ["いつかこうしゃを", "でるひがきても", "わすれたものは", "なにもないよ", "このてのひらに", "ぜんぶあるから", "おとなじゃなくて", "ともだちでいる"] + CHO1[8:],
       "終わり": ["まだせいふくの", "ままで"]}
def lyr_bars(n): return [j for j, l in enumerate(MEL[n]) if l != "R:4"]
BAD = []
for _k, _v in LYR.items():
    if _k not in MEL: continue
    bars = lyr_bars(_k); assert len(bars) == len(_v), (_k, len(bars), len(_v))
    for w, j in zip(_v, bars):
        if len(morae(w)) != sum(1 for x in MEL[_k][j].split() if not x.startswith("R")): BAD.append((_k, j, w, len(morae(w))))
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
assert not any(("ほうかご" in w or "ぽけ" in w) for v in LYR.values() for w in v)
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)
def phrase(s, mode):
    out = []; pos = 0.0; first = True
    for x in s.split():
        m = _re.match(r"^([A-G][#b]?\d|R):([0-9.]+)(%\d+)?([!,_]?)$", x)
        if not m: out.append(x); continue
        n, L, vel, mk = m[1], float(m[2]), m[3] or "", m[4]
        if n == "R": out.append(x); pos += L; continue
        if mode == "fan" and (first or L >= 1.5): mk = "!"
        out.append(f"{n}:{m[2]}{vel}{mk}"); pos += L; first = False
    return " ".join(out)
def up12(s): return " ".join(x if x.startswith("R") else N(midi(x.split(":")[0]) + 12) + ":" + ":".join(x.split(":")[1:]) for x in s.split())

# ================= 楽器（辞書の音色） =================
LEAD = NT.lead(S, lp=4800, bright=0.4)
KL, KR = NT.piano(S)
PAD = NT.pad(S)
BASS = NT.bass(S)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 2251), G2.Strummer(GR, S, 2252)
DL = DR_ = None
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.018, pan=0, reverb=0.3)
def simple(ch):
    m = _re.match(r"([A-G][b#]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def sh_open(b):
    c = simple(S.chords[b]); return G2.open_shape(c) or G2.low_shape(c, with_third=True)
TRI = [None]
def strum(b, pl, pr, fe=8):
    c = simple(S.chords[b]); TRI[0] = G2.triad(c, TRI[0], top_lo=64, top_hi=76, groups=((2, 3, 4), (3, 4, 5)))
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
    r = bnote(b, 43); f = r + 7
    KL.bar(b, {"long": f"{N(r)}:4", "half": f"{N(r)}:2 {N(f)}:2", "walk": f"{N(r)}:1.5 {N(f)}:0.5 {N(r + 12)}:1 {N(f)}:1"}[kind])
ST_GAP = ("D-u-D-------D-u-", "D---D-u-----D---")                              # A: 8分のかき鳴らしを、間をあけて（見本1の考え方）
ST_8 = ("D-u-D-u-D-u-D-u-", "D-u-D---D-u-D-u-")
ST_RISE = ("D-------D-------", "D---D---D---D-u-", "D-u-D-u-D-u-D-u-")
BA = (("x-------x---x---", "0 0 4"), ("x-----x---x-x---", "0 4 0 2"))
BB = (("x---x---x---x---", "0 0 0 4"), ("x-x-x-x-x-x-x-x-", "0 0 0 0 0 0 4 2"))
BCH = (("x-x-x-x-x--xx-x-", "0 0 0 0 0 4 4 2"), ("x-x-x-x-x-x-x-x-", "0 0 4 0 0 0 2 a"))
LIB = Library(seed=2250)
DR = {}
def fitd(name, n, kind, **c):
    if name not in CH: return
    try: DR[name] = LIB.fit(n, kind=kind, bpm=BPM, sources=["GMD"], **c)
    except Exception: DR[name] = LIB.fit(n, kind=kind, bpm=BPM, **c)
fitd("A1", 12, "verse", dynamics="soft"); fitd("A2", 8, "verse", need_ride=True); fitd("B1", 8, "pre")
fitd("サビ1", 16, "chorus"); fitd("サビ2", 16, "chorus", need_ride=True); fitd("ラスサビ", 16, "chorus", dynamics="hard"); fitd("間奏", 8, "chorus", need_ride=True)
def crash(bar): return {**bar, "c": "c" + bar["c"][1:]}
FORGOT = [up12(line(HOOK1, 0, TC)), up12(line(HOOK2, 1, TC)).rsplit(" ", 1)[0] + " R:1"]   # 忘れ物のフレーズ: 最後の1音（A）を鳴らさない
assert abs(sum(float(x.split(":")[1]) for x in FORGOT[1].split()) - 4) < 1e-6

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if VOCAL and n in LYR and ln != "R:4":
        V.bar(b, ln); LY.bar(b, ln, LYR[n][lyr_bars(n).index(i)])
    elif ln != "R:4" and n not in ("前奏", "終わり"):
        LEAD.bar(b, phrase(ln, "soft"))
    if n in DR: put_bar(D, b, DR[n][i])
    if n == "前奏":                                         # 声だけで1行 → バンドがいっせいに。リードの「忘れ物のフレーズ」
        if i == 1 and not VOCAL: LEAD.bar(b, phrase(ln, "fan"))
        if i == 0 and not VOCAL: LEAD.bar(b, phrase(ln, "fan"))
        if i == 1: put_bar(D, b, dict(k=NO, s="............X.XX", h=NO, t="........1.2.....", c=NO))
        if i >= 2:
            j = i - 2
            strum(b, ST_8[j % 2], ST_8[(j + 1) % 2]); bline(b, *BCH[j % 2]); kl(b, "half"); held(PAD, b, 64, "?:4")
            if j in (0, 1): LEAD.bar(b, phrase(FORGOT[j], "fan"))
            if j in (2, 3): held(KR, b, 69, "?:1 R:0.5 ?:0.5 R:1 ?:1")
            put_bar(D, b, [crash(dict(k="X.....X.X.......", s="....X.......X...", h="x.x.x.x.x.x.x.x.", t=NO, c=NO)), dict(k="X.....X.X.....X.", s="....X.......X...", h="x.x.x.x.x.x.x.x.", t=NO, c=NO),
                           dict(k="X.......X.X.....", s="....X.......X...", h="x.x.x.x.x.x.xox.", t=NO, c=NO), dict(k="X.....X.X.......", s="....X.......X..x", h="x.x.x.x.x.x.x.x.", t=NO, c=NO),
                           dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.x.x.x.x.", t=NO, c=NO), dict(k="X.......X.....X.", s="....X...X.X.XXXX", h=NO, t="........11..22..", c=NO)][j])
    elif n in ("A1", "A2"):                                 # かき鳴らしに間をあける。ベースはまばら
        strum(b, ST_GAP[i % 2], ST_GAP[(i + 1) % 2] if (n == "A2" or i >= 4) else None); bline(b, *BA[i % 2]); kl(b, "long" if i % 4 < 2 else "half")
        if n == "A2" or i >= 8: held(PAD, b, 64, "?:4")
    elif n == "B1":                                         # 1行ずつ上がる
        strum(b, ST_RISE[min(2, i // 3)], ST_RISE[min(2, (i + 1) // 3)]); bline(b, *BB[0 if i < 4 else 1]); kl(b, "half"); held(PAD, b, 64 + (i // 4) * 2, "?:4")
        if i == L - 2: RIS.bar(b, "C5:8")
    elif n in ("サビ1", "サビ2", "ラスサビ"):
        strum(b, ST_8[i % 2], ST_8[(i + 1) % 2]); bline(b, *BCH[i % 2]); kl(b, "half"); held(PAD, b, 66, "?:4"); held(KR, b, 69, "R:0.5 ?:1, R:0.5 ?:2,")
        if i in (0, 8): put_bar(D, b, crash(DR[n][i]))
        if n == "ラスサビ" and last: LEAD.bar(b, phrase(up12(line(HOOK2, 1, TC)), "fan"))     # やっと最後の1音（A）を鳴らす = 忘れ物を届ける
    elif n == "間奏":                                        # 忘れ物のフレーズを受けつぐ（最後はやはり1音足りない）
        LEAD.bar(b, phrase([FORGOT[0], "A5:0.5 B5:0.5 C#6:0.5 E6:0.5 F#6:1 E6:1", "E6:0.75 D6:0.25 C#6:0.5 B5:0.5 A5:1 G5:1", "F#5:0.5 A5:0.5 D6:1 C#6:0.5 D6:0.5 E6:1",
                               "F6:1 E6:0.5 D6:0.5 B5:1 A5:1", "G#5:0.5 B5:0.5 C#6:0.5 E6:0.5 C#6:1 B5:1", FORGOT[0], FORGOT[1]][i], "fan"))
        strum(b, ST_8[i % 2], ST_8[(i + 1) % 2]); bline(b, *BCH[i % 2]); kl(b, "half"); held(PAD, b, 64, "?:4")
        if i == 0: put_bar(D, b, crash(DR[n][0]))
    elif n == "B2":                                         # 静けさ: 歌とピアノだけ（音の種類を減らす）→ 最後の2小節でギターとドラムが戻る
        held(KR, b, 67, "?:1 ?:1 ?:1 ?:1" if i < 6 else "?:0.5 ?:0.5 ?:0.5 ?:0.5 ?:0.5 ?:0.5 ?:0.5 ?:0.5"); KL.bar(b, f"{N(bnote(b, 43))}:4")
        if i >= 6:
            strum(b, ST_RISE[i - 5], ST_RISE[i - 5]); held(PAD, b, 64, "?:4"); bline(b, *BB[i - 6])
            put_bar(D, b, [dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.x.x.x.x.", t=NO, c=NO), dict(k="X...X...X...X...", s="X.X.X.X.XXXXXXXX", h=NO, t="........1.2.3.4.", c=NO)][i - 6])
            if i == 6: RIS.bar(b, "C5:8")
    elif n == "終わり":                                     # 楽器が1つずつ抜ける。歌は「ままで」で止まる。IV で終わる
        held(PAD, b, 64, "?:4")
        if i < 4: held(KR, b, 69, "?:2 ?:2")
        if i < 3: strum(b, "D-u-D-u-D-------", "D---D---D-------" if i < 2 else None)
        if i < 2: bline(b, "x-------x-------", "0 0")
        if i < 1: put_bar(D, b, crash(dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.x.x.x.x.", t=NO, c=NO)))
        if i == 1: put_bar(D, b, dict(k="X...............", s=NO, h=NO, t=NO, c="r...r...r...r..."))
        if i == 5: KL.bar(b, "D3:4")
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.desc = ("仮: 眠れない辞書の曲調の NIKKE の曲の15曲め（ナガ）。102・イ長調。声だけでサビの頭の1行を歌って始まり、バンドがいっせいに入る。"
          "前奏と間奏のリードは最後の1音を鳴らさない「忘れ物のフレーズ」で、ラスサビの最後にやっと鳴らす。B2 は歌とピアノだけ。"
          "終わりは楽器が1つずつ抜け、歌は「ままで」で止まり、IV の和音で終わる。自作")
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
FG = {"前奏": 2.1, "A1": 2.4, "B1": 2.2, "サビ1": 1.85, "間奏": 1.95, "A2": 2.25, "B2": 2.5, "サビ2": 1.85, "ラスサビ": 1.8, "終わり": 2.3}
FG = {k: v for k, v in FG.items() if k in CH}
FG.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("FG", "").split(",") if "=" in x)})
final_gain(path, FG)
if not PREVIEW: scene_gain(path, S, {"A1": 0.8, "A2": 0.84, "B2": 0.85, "間奏": 0.9, "サビ1": 1.22, "サビ2": 1.26, "ラスサビ": 1.32}, only=lambda p: "主役" not in p["role"])
if "間奏" in CH and not PREVIEW:                                                  # v3: 間奏のリードが曲のいちばんの山になっていたので少し下げる
    js = load(path); a0, aL = S.sc("間奏")[0], 8
    for p_ in js["parts"]:
        if p_.get("role", "").startswith("主役"):
            g = list(p_.get("barGain", [1] * S.nb)) + [1] * S.nb
            for k in range(a0, a0 + aL): g[k] = round(g[k] * 0.8, 4)
            p_["barGain"] = g[:S.nb]
    save(path, js)
js = load(path)                                                                    # 主役と広がりも空間系に（エコーは外す）
for p_ in js["parts"]:
    r = p_.get("role", "")
    if r.startswith("主役"):
        p_["fx"] = [f for f in p_.get("fx", []) if f.get("type") not in ("pingpong", "delay")] + [{"type": "plate", "mix": 0.28, "size": 2.6, "tone": -0.25, "predelay": 25, "lowcut": 350}, {"type": "widen", "mix": 0.5}]
    elif "うしろの広がり" in r:
        p_["fx"] = p_.get("fx", []) + [{"type": "plate", "mix": 0.35, "size": 3.2, "tone": -0.3, "predelay": 15, "lowcut": 250}, {"type": "widen", "mix": 0.75}]
save(path, js)
js = load(path); drum_center(js); js["human"] = 0.35; js["guitarWobble"] = False; js["swing"] = 0.0; js["swing16"] = 0.0
MIXDB = {"指弾き": -4.0, "ピアノ": 0.0, "ギター": -1.5, "主役": 3.0, "うしろ": -1.0, "上がっていく": -0.4}
if VOCAL:
    for _k in ("ギター", "ピアノ", "うしろ"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^[^:]+:0(\.0*)?([%!,].*)?$", x))
save(path, js)
if VOCAL and not PREVIEW:                                                          # 調声（パンくずの星座と同じ声）: A は話すように裏の短い音を軽く、B は上がる所を押し、サビは頭を強く高く跳ねる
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
            if up and on: mk += "/"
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
    base = {"intro": 0.04, "verse": -0.1, "pre": 0.0, "chorus": 0.16, "bridge": -0.26, "outro": -0.14}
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
    for src, off in LAYERS[1:]:
        src["pan"] = off; js["vocals"].append(src)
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
    print("  声の FX: サビは1オクターブ下の声を重ねる・本線の残響を深く")
    save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
