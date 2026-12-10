# U16-01「借りたままの傘」（仮）— 2026-12-10 人間「眠れない辞書みたいなシンプルな曲を作って」→ 両方（BGM と歌入り）
# 眠れない辞書（u15_02_0302a.py）の「シンプルさ」（主役のシンセ・クリーンギター左右・指弾きのベース・Naked Drums・目立たないピアノと広がり、転調なし）を見本にした新しい曲。
# 旋律・和音・歌詞・形はこの曲のために書いた。辞書とは、調（ニ長調）・テンポ（104）・始まり方（8分のかき鳴らしとリム）・終わり方（止めて和音が残る）・主役の音色を変えた。
# 物語: 雨の日に借りた傘を、晴れた日にやっと返しに行く。言う言葉を口の中で練習して、チャイムを押す。ほしかったのは傘じゃなくて、となりの小さな空の青さ。
# この曲だけの音: しずくのような高い粒（雨あがり）・落ちサビのチャイムの「ピンポン」・サビ7小節めの借り物の和音（B♭maj7）
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
VOCAL = _os.environ.get("VB_VOCAL") == "1"

S = Song("99", "u16-01-kasa", "借りたままの傘（仮）", "The Umbrella I Still Have", 104, 4, "D", "major", "歌もののポップロック（シンプル・眠れない辞書の形を見本に）")
S.kit = "naked"; S.flags = "--bass finger " + S.flags + " --space room --space-wet 0.12"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.4

CH = {"雨あがり": ["Dmaj9", "A/C#", "Bm7", "G6", "Em9", "F#m7", "Gmaj7", "A7sus4"],
      "A1": ["Dmaj7", "Gmaj7", "F#m7", "Bm7", "Em7", "A7sus4", "Dmaj7", "D7", "Gmaj7", "Gm6", "F#m7", "B7", "Em9", "A/G", "F#m7", "A7sus4"],
      "B1": ["Bm7", "G6", "A", "F#m7", "Bm7", "Em7", "Gmaj7", "A7"],
      "サビ1": ["G", "A/G", "F#m7", "Bm7", "Em9", "F#7", "Bm7", "D7/A", "G", "A/G", "F#m7", "B7", "Em9", "Bbmaj7", "D/A", "A7sus4"]}
CH["A2"] = CH["A1"][:4] + CH["A1"][12:]; CH["B2"] = CH["B1"]; CH["サビ2"] = CH["サビ1"]
CH["晴れ間"] = ["Dmaj9", "A/C#", "Bm7", "G6"] * 2
CH["落ちサビ"] = ["G", "A/G", "F#m7", "Bm7", "Em9", "Bbmaj7", "Gmaj7", "A7sus4"]
CH["サビ3"] = CH["サビ1"]; CH["傘をたたむ"] = ["G", "A/G", "Dmaj9", "Dmaj9"]
KIND = {"雨あがり": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "A2": "verse", "B2": "pre", "サビ2": "chorus", "晴れ間": "solo", "落ちサビ": "bridge", "サビ3": "chorus", "傘をたたむ": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {2, 4, 6, 7, 9, 11, 1}

# ================= 旋律（歌の高さで書く。BGM の主役のシンセも同じ高さで弾く）=================
M_A = ["R:0.5 F#4:0.5 A4:0.5 B4:0.5 A4:1 F#4:1", "R:0.5 E4:0.5 F#4:0.5 A4:0.5 E4:0.5 D4:1.5",
       "R:0.5 B4:0.5 C#5:0.5 D5:0.5 B4:1 A4:1", "F#4:1 E4:0.5 F#4:1.5 R:1",
       "R:0.5 G4:0.5 A4:0.5 B4:0.5 A4:0.5 G4:0.5 F#4:1", "R:0.5 E4:0.5 F#4:0.5 G4:0.5 A4:0.5 B4:1.5",
       "R:1 A4:0.5 B4:0.5 C#5:0.5 A4:1.5", "D5:0.75 C#5:0.25 B4:0.5 A4:0.5 B4:1 R:1",
       "R:0.5 B4:0.5 A4:0.5 G4:0.5 F#4:1 G4:1", "R:0.5 Bb4:0.5 A4:0.5 G4:0.5 D4:0.5 E4:1.5",
       "R:0.5 F#4:0.5 A4:0.5 C#5:0.5 B4:1 A4:1", "D#5:1 C#5:0.5 B4:0.5 A4:1 R:1",
       "R:0.5 G4:0.5 B4:0.5 D5:0.5 E5:1 D5:1", "R:0.5 C#5:0.5 B4:0.5 A4:0.5 F#4:0.5 G4:1.5",
       "R:0.5 F#4:0.5 E4:0.5 F#4:0.5 A4:1 C#5:1", "E5:1.5 D5:0.5 C#5:0.5 A4:1.5"]
M_B = ["R:1 B4:0.5 C#5:0.5 D5:0.5 B4:0.5 F#4:1", "R:0.5 G4:0.5 A4:0.5 B4:0.5 D5:0.5 B4:0.5 A4:1",
       "R:0.5 A4:0.5 C#5:0.5 E5:0.5 D5:0.5 C#5:0.5 A4:1", "C#5:1 B4:0.5 A4:0.5 F#4:1 R:1",
       "R:0.5 B4:0.5 C#5:0.5 D5:0.5 E5:0.5 D5:0.5 B4:1", "R:0.5 E5:0.5 D5:0.5 B4:0.5 A4:0.5 G4:1.5",
       "R:0.5 D5:0.5 E5:0.5 D5:0.5 B4:0.5 A4:0.5 B4:1", "A4:1 C#5:1 E5:2"]
M_C = ["R:0.5 B4:0.5 D5:0.5 E5:1 D5:0.5 B4:1", "R:0.5 A4:0.5 C#5:0.5 D5:0.5 E5:0.5 F#5:1 E5:0.5",
       "D5:0.5 C#5:0.5 A4:0.5 C#5:0.5 D5:0.5 C#5:0.5 A4:1", "B4:0.75 A4:0.25 F#4:0.5 A4:0.5 B4:1 R:1",
       "R:0.5 E5:0.5 D5:0.5 B4:0.5 G4:0.5 A4:0.5 B4:1", "R:0.5 F#4:0.5 A#4:0.5 C#5:0.5 E5:0.5 C#5:1.5",
       "R:0.5 D5:0.5 C#5:0.5 B4:0.5 A4:0.5 B4:0.5 D5:1", "C5:1 B4:0.5 A4:0.5 F#4:1 R:1",
       "R:0.5 B4:0.5 D5:0.5 E5:0.5 D5:0.5 B4:0.5 D5:1", "R:0.5 C#5:0.5 E5:0.5 F#5:0.5 E5:0.5 C#5:1.5",
       "R:0.5 A4:0.5 C#5:0.5 E5:0.5 D5:0.5 C#5:0.5 A4:1", "D#5:1.5 C#5:0.5 B4:1 R:1",
       "R:0.5 G4:0.5 B4:0.5 D5:0.5 E5:2", "R:0.5 F5:0.5 D5:0.5 Bb4:0.5 A4:2",
       "D5:1.5 C#5:0.5 D5:2", "E5:1.5 D5:0.5 A4:2"]
HOOK = ["R:4", "R:4", "R:4", "R:4", "R:0.5 B4:0.5 D5:0.5 E5:1 D5:0.5 B4:1", "R:0.5 A4:0.5 C#5:0.5 E5:2.5", "R:0.5 D5:0.5 B4:0.5 F#5:1 E5:1.5", "E5:2 R:2"]
SOLO = ["R:1 A5:0.5 G5:0.5 F#5:1 D5:1", "E5:1.5 C#5:0.5 E5:1 A5:1", "R:0.5 D5:0.5 F#5:0.5 A5:0.5 B5:1 A5:1", "G5:1 E5:0.5 B4:2.5",
        "R:1 B5:0.5 A5:0.5 F#5:1 E5:1", "C#5:1 E5:1 A5:2", "B5:0.75 A5:0.25 F#5:1 D5:1 B4:1", "D5:0.5 E5:0.5 G5:0.5 A5:0.5 B5:2"]
MEL = {"雨あがり": HOOK, "A1": M_A, "B1": M_B, "サビ1": M_C, "A2": M_A[:4] + M_A[12:], "B2": M_B, "サビ2": M_C, "晴れ間": SOLO,
       "落ちサビ": M_C[:8], "サビ3": M_C[:15] + ["E5:1.5 F#5:0.5 D5:2"], "傘をたたむ": ["R:4", "R:4", "R:4", "R:4"]}
for _k, _v in MEL.items():
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1].rstrip("!,")) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)

# 歌詞（1小節の音の数＝かなの数。「っ」「ー」なし・曲名なし。直接の言葉と、たとえを使い分ける）
LYR = {"A1": ["あめあがり", "みずたまり", "へやのすみ", "のかさ", "なんどめかの", "はれのひに", "ようやく", "あるきだす",
              "あおいえの", "ほそいほね", "きみのくせ", "みたいに", "すこしだけ", "ゆがんでて", "わらえるね", "ひとりで"],
       "A2": ["しんごうの", "あおいろも", "せなかおす", "ように", "かえしたら", "おわるのか", "それともね", "はじまる"],
       "B1": ["いうことば", "くちのなかで", "まるめながら", "ころがす", "ありがとうと", "ごめんねを", "どちらさきに", "いおう"],
       "B2": ["あとすこし", "かどのさきに", "きみのいえが", "みえるよ", "ふるえるての", "かさのえを", "ぎゅうとにぎり", "なおす"],
       "サビ1": ["はれたひの", "かさのように", "いらないなんて", "いわないで", "あめのひだけ", "おもいだす", "そんなきもち", "じゃないよ",
               "ほんとうはね", "ほしいのは", "かさじゃなくて", "きみの", "となりの", "ちいさな", "そらの", "あおさ"],
       "サビ2": ["ぬれたかた", "かくしたきみ", "ありがとうさえ", "いえなくて", "かぜのむきが", "かわるころ", "そのひのこと", "おもうよ",
               "かえすたびに", "ふえるのは", "かさじゃなくて", "ことば", "ふたりの", "あいだの", "あめの", "におい"],
       "落ちサビ": ["ちゃいむをね", "ならすゆびが", "すこしまようの", "はれなのに", "あけたとびら", "そのさきで", "きみがわらう", "おまたせ"],
       "サビ3": ["はれたひの", "かさのように", "いらないなんて", "いわないで", "あめのひだけ", "おもいだす", "そんなきもち", "じゃないよ",
               "ほんとうはね", "ほしいのは", "かさじゃなくて", "きみの", "こんどは", "ぼくから", "かさを", "さすよ"]}
for _k, _v in LYR.items():
    for _j, _w in enumerate(_v):
        assert len(morae(_w)) == sum(1 for x in MEL[_k][_j].split() if not x.startswith("R")), (_k, _j, _w, MEL[_k][_j])
V = Voice(S, vol=0.17, delay=0.14, bright=0.0, patch="kfbSineLead", low=False)

def phrase(s, mode):
    """シンセの緩急: A は裏の短い音を切って弱く、サビは頭とのばす音を強く、落ちはそっと"""
    out = []; pos = 0.0; first = True
    for x in s.split():
        m = _re.match(r"^([A-G][#b]?\d|R):([0-9.]+)([!,_]?)$", x)
        if not m: out.append(x); continue
        n, L, mk = m[1], float(m[2]), m[3]
        if n == "R": out.append(x); pos += L; continue
        on = abs(pos - round(pos)) < 1e-6
        if mode == "verse" and not on and L in (0.5, 0.75): out += [f"{n}:{L - 0.25:g},", "R:0.25"]; pos += L; first = False; continue
        if mode == "chorus" and (first or L >= 1.5): mk = "!"
        elif mode in ("verse", "soft") and not on: mk = mk or ","
        out.append(f"{n}:{L:g}{mk}"); pos += L; first = False
    return " ".join(out)
MODE = {"verse": "verse", "pre": "pre", "chorus": "chorus", "intro": "chorus", "solo": "chorus", "bridge": "soft", "outro": "soft"}

# ================= 楽器（シンプル: 主役のシンセ・クリーンギター左右・指弾きのベース・Naked Drums・目立たないピアノと広がり）=================
LEAD = S.track("主役（丸いシンセ）", "lead", patch="picoLeadRound", volume=0.085, pan=0.0, reverb=0.24,
               fx=[{"type": "filter", "kind": "lowpass", "freq": 5200, "q": 0.6}, {"type": "pingpong", "beats": 0.75, "mix": 0.13, "feedback": 0.24}])
LEAD2 = S.track("主役の重ね（はじく音）", "lead", patch="surgeNicePluck", volume=0.04, pan=0.0, reverb=0.2,
                fx=[{"type": "filter", "kind": "lowpass", "freq": 5000, "q": 0.6}, {"type": "eq", "low": -3, "mid": 0, "midHz": 1400, "high": -2}])
BASS = S.track("指弾きのベース", "bass", **{**rock_bass_spec(0.2), "ampDrive": 0.15})
CSP = lambda v, pn: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "reverb": 0.22, "humanPitch": 0, "sustain": 2.2, "release": 0.6,
                     "fx": [{"type": "filter", "kind": "highpass", "freq": 140, "q": 0.7}]}
GL = [S.track(f"Lギター（クリーン）{i + 1}弦め", "guitar", **CSP(0.075, -0.55)) for i in range(6)]
GR = [S.track(f"Rギター（クリーン）{i + 1}弦め", "guitar", **CSP(0.075, 0.55)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 1611), G2.Strummer(GR, S, 1612)
PIANO = [S.track(f"ピアノ{i + 1}", "piano", volume=0.04, pan=0.0, reverb=0.35) for i in range(3)]
PNL = S.track("ピアノ（左手）", "piano", volume=0.04, pan=0.0, reverb=0.35)
PAD = [S.track(f"うしろの広がり{i + 1}", "pad", patch="surgePadVerbPad", volume=0.012, pan=0.0, reverb=0.4, fx=[{"type": "filter", "kind": "lowpass", "freq": 4200, "q": 0.6}]) for i in range(3)]
DROP = S.track("しずくの粒", "lead", patch="surgeKeysBellPiano", volume=0.03, pan=0.35, reverb=0.45, fx=[{"type": "filter", "kind": "lowpass", "freq": 6500, "q": 0.6}, {"type": "pingpong", "beats": 0.75, "mix": 0.25, "feedback": 0.3}])
CHIME = S.track("チャイム（ピンポン）", "lead", patch="surgeKeysBellKeys2156", volume=0.04, pan=-0.2, reverb=0.4, fx=[{"type": "filter", "kind": "lowpass", "freq": 6000, "q": 0.6}])
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.02, pan=0, reverb=0.3)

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
    c = simple(S.chords[b]); lo = G2.low_shape(c, with_third=True); TRI[0] = G2.triad(c, TRI[0], top_lo=66, top_hi=74, groups=((2, 3, 4), (3, 4, 5)))
    SL.bar(b, pl, lo); SR.bar(b, pr, TRI[0])
ARP_A = ("0-----2-1---3-2-", "0---1-2---3---2-")          # A: 間をあけて、2つめの音を裏に置く（なぞるだけの分散和音にしない）
ARP_C = ("0-2-1-3-2-4-3-1-", "0-3-2-1-4-2-3-1-")
ST_I = ("D-u-D-u-D-u-D-u-", "D-u-D-u-D-U-D-u-")           # 雨あがり: 8分のかき鳴らし（見本の1つめ）
ST_B = ("D-u-D-U-D-u-D-U-", "D-U-D-u-D-U-D-u-")           # B: 8分で押す
ST_C = ("D-u-D-u-D-u-D-u-", "D---D-u---u-D-u-", "D-u-D-u-D-u-D-U-", "D---D-u---u-D---")

def bline(b, pat, steps, lo=28):
    ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else root(ch); r = lo + ((PCX[bn] - lo) % 12)
    cp = {x % 12 for x in voice(ch, 60, 4)}
    ok = {pc for pc in SCL if pc in cp or not any((pc - c) % 12 in (1, 11) for c in cp)} | cp | {r % 12}
    L = [m for m in range(r - 12, r + 25) if m % 12 in ok]; z = L.index(r)
    st = steps.split(); n = pat.count("x")
    seq = [L[z - 1] if x == "a" else L[z + int(x)] for x in (st * 16)[:n]]
    it = iter(seq); BASS.bar(b, grid(pat, lambda i: next(it)))
BV = (("x---------x---x-", "0 0 4"), ("x-------x-----x-", "0 7 a"), ("x---------x-x---", "0 2 4"), ("x-------x---x---", "0 4 7"))        # この曲の型（ほかの曲と似せない）
BC = (("x---x---x-x---x-", "0 0 7 4 0"), ("x-x---x---x---x-", "0 0 4 2 a"), ("x---x-x---x-x---", "0 7 0 4 2"), ("x-x-x---x---x-x-", "0 0 0 4 7 a"))

LIB = Library(seed=1611); TR = _rnd.Random(1611)
GR_ = {"pop": [dict(k="X......xX.......", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.x.....X.....x.", s="....X..o....X...", h="x.x.x.x.x.x.x.xO")],   # この曲のキック（辞書と変える）
       "pop16": [dict(k="X......xX.x.....", s="....X.......X...", h="xxx.xxx.xxx.xxx."), dict(k="X.x...x.X.......", s="....X..o....X.o.", h="xxxxxxx.xxx.xxxO")],
       "rimv": [dict(k="X.......X..x....", s=NO, h="x...x...x...x...", c=NO), dict(k="X...........x...", s=NO, h="x...x...x.x.x...")],
       "half": [dict(k="X.......x.x.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="X..x......x.....", s="........X.....o.", h="x.x.x.x.x.x.x.x.")],
       "ride": [dict(k="X......x..X.....", s="....X.......X...", h=NO, c="r.r.u.r.r.r.u.r."), dict(k="X.x.......X.x...", s="....X..o....X.o.", h=NO, c="r.r.u.r.r.r.u.r.")],
       "tom": [dict(k="X.......X.......", s=NO, h=NO, t="4...4...4...4..."), dict(k="X.......X.......", s="............x.x.", h=NO, t="4...4...4.4.4...")]}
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
        f = LIB.gmd_fill_bar(bpm=104, energy=(0.45, 0.9))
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
    if VOCAL and n in LYR:                               # 歌う所: 主役のシンセは鳴らさない（歌をなぞるリードはなし）
        ln = MEL[n][i]; V.bar(b, ln); LY.bar(b, ln, LYR[n][i])
    elif MEL[n][i] != "R:4": LEAD.bar(b, phrase(MEL[n][i], MODE[kd])); LEAD2.bar(b, phrase(MEL[n][i], MODE[kd]))
    if n == "雨あがり":                                   # 左の8分のかき鳴らしとリムだけ → しずく → 5小節めでベースとキック
        SL.bar(b, ST_I[i % 2], G2.low_shape(simple(S.chords[b]), with_third=True))
        drum(b, "rimv", i=i) if i < 4 else drum(b, "half", fill="lin8" if last else None, crash_=i == 4, i=i)
        if i in (1, 3): ts = sorted(voice(S.chords[b], 86, 3)); DROP.bar(b, f"R:1.5 {N(ts[2])}:0.5, R:1 {N(ts[1])}:0.5, R:0.5")
        if i >= 4: bline(b, *BV[i % 4]); SR.arp(b, ARP_A[i % 2], sh_open(b))
        if i >= 6: held(PAD, b, 62, "?:4")
    elif kd == "verse":                                  # A: 右は間をあけた分散和音、左は頭だけ。ハーフタイム
        SR.arp(b, ARP_A[i % 2], sh_open(b))
        SL.bar(b, "D-------D-------" if i % 2 else "D---------------", G2.low_shape(simple(S.chords[b]), with_third=True)) if (i >= 4 or n == "A2") else None
        drum(b, "rimv" if (n == "A1" and i < 4) else "half", fill=fill_at(i, L) if (i % 4 == 3) else None, i=i)
        bline(b, *BV[i % 4])
        if n == "A1" and i in (1, 5): ts = sorted(voice(S.chords[b], 86, 3)); DROP.bar(b, f"R:2.5 {N(ts[2])}:0.5, R:1")
        if n == "A2": PNL.bar(b, f"{N(low_root(S.chords[b], 40))}:4,")
    elif kd == "pre":                                    # B: 左右で8分を押す。後半はライド
        strum(b, ST_B[i % 2], ST_B[(i + 1) % 2])
        drum(b, "ride" if i >= 4 else "pop", fill=fill_at(i, L), crash_=i == 0, i=i); bline(b, *BC[i % 4])
        if i >= 4: held(PAD, b, 62, "?:4")
        if i == L - 2: RIS.bar(b, "D4:8")
    elif kd == "chorus":                                 # サビ: 左右でかき鳴らす。ピアノの右手と広がり
        big = n == "サビ3"
        strum(b, ST_C[i % 4], ST_C[(i + 2) % 4]); held(PAD, b, 64, "?:4"); held(PIANO, b, 67, "R:0.5 ?:1.5, R:0.5 ?:1.5,")
        drum(b, "pop16" if big and i >= 8 else ("ride" if n == "サビ2" and i >= 8 else "pop"), fill=fill_at(i, L), crash_=i % 4 == 0, i=i); bline(b, *BC[(i + 1) % 4])
    elif kd == "solo":                                   # 晴れ間: 分散和音とライド、主役のシンセ
        SR.arp(b, ARP_C[i % 2], sh_open(b)); SL.bar(b, "D-------D---D-u-", G2.low_shape(simple(S.chords[b]), with_third=True))
        drum(b, "ride", fill=fill_at(i, L), crash_=i == 0, i=i); bline(b, *BV[i % 4])
    elif n == "落ちサビ":                                # ギターと歌だけ。1小節めの終わりにチャイム。後半にベースと広がりが戻る
        SR.arp(b, ARP_A[i % 2], sh_open(b)); held(PIANO, b, 62, "R:1 ?:3,") if i >= 2 else None
        if i == 0: CHIME.bar(b, "R:3 F#5:0.5 D5:0.5")
        if i == 1: CHIME.bar(b, "D5:2 R:2")
        if i >= 4: bline(b, "x-------x-------", "0 4"); held(PAD, b, 62, "?:4")
        if i == L - 1: put_bar(D, b, dict(k=NO, s="........x.x.xXxX", h=NO, t=NO, c=NO)); RIS.bar(b, "D4:4")
    elif n == "傘をたたむ":                              # 全員で1回止めて、ギターの和音だけが残る
        if i < 2: strum(b, ST_C[i], ST_C[i + 2]); bline(b, *BC[i]); drum(b, "pop", crash_=i == 0, i=i); held(PAD, b, 62, "?:4")
        if i == 2:
            SL.bar(b, "D---------------", G2.low_shape(simple(S.chords[b]), with_third=True)); SR.bar(b, "D---------------", sh_open(b))
            BASS.bar(b, f"{N(low_root(S.chords[b], 38))}:4"); put_bar(D, b, dict(k="X" + "." * 15, s="X" + "." * 15, h=NO, t=NO, c="C" + "." * 15))
            held(PIANO, b, 66, "?:4")
        if i == 3: SR.arp(b, "0-1-2-3-4-------", sh_open(b))
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.fade_out = 0
S.desc = ("仮: 眠れない辞書のシンプルさを見本にした新しい歌もののポップロック。104・ニ長調・転調なし。主役の丸いシンセ（picoLeadRound＋はじく音）・クリーンギター左右（crystal・コーラスなし）・指弾きのベース・Naked Drums・目立たないピアノと広がり。"
          "雨あがりの8分のかき鳴らしとリムで始まり、しずくの粒、落ちサビのチャイム、サビの借り物の和音 B♭maj7。最後は止めて、ギターの和音だけが残る。自作")
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, final_gain, scene_gain
path = _sys.argv[1]
js = load(path); SL.velocity(js); SR.velocity(js); save(path, js)
final_gain(path, {"雨あがり": 3.5, "A1": 2.4, "B1": 1.0, "サビ1": 1.7, "A2": 0.8, "B2": 1.1, "サビ2": 2.0, "晴れ間": 1.4, "落ちサビ": 1.6, "サビ3": 2.3, "傘をたたむ": 1.6})
scene_gain(path, S, {"A1": 0.85, "B1": 1.0, "サビ1": 1.2, "A2": 0.9, "B2": 1.05, "サビ2": 1.25, "晴れ間": 1.15, "落ちサビ": 0.8, "サビ3": 1.35, "傘をたたむ": 0.9},
           only=lambda p: "主役" in p["role"])
js = load(path); drum_center(js); js["human"] = 0.35; js["guitarWobble"] = False; js["swing16"] = 0.0; js["grooveFeel"] = "laid"
MIXDB = {"指弾き": -3.5, "ピアノ": 3.5, "クリーン": 3.5, "主役": 5, "主役の重ね": -4, "うしろの広がり": -0.5}   # 2回めの測定で主役 +2・和音の楽器 -0.5
# ミックスダウン（v1 のサビ1 32+16）: ベース -19.7・ドラム -20.6・クリーン -24.5・主役 -26.8・ピアノ -53.8（聞こえない）
#   → 主役 +3（主役の中域が伴奏より -2.5dB）、ベース -1.5（ベース − ドラム +0.9）、ピアノ +6（目立たないが聞こえるくらいに）
if VOCAL:   # 歌の版の測定（サビ2 72+16）: 和音の楽器の低中域がベースより +4.9dB（こもる）→ クリーン・ピアノ・広がり -1
    for _k in ("クリーン", "ピアノ", "うしろの広がり"): MIXDB[_k] = MIXDB.get(_k, 0) - 1.0
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^R:0(\.0*)?$", x))
save(path, js)
if VOCAL:                                                                          # 調声（この曲用）
    from vt3x_lib import backing, remark, vocal_polish, voice_by_scene, sing_ends, harmony
    backing(path, 0.9)
    scene_gain(path, S, {"A1": 0.85, "A2": 0.88, "サビ1": 1.05, "サビ2": 1.05}, only=lambda p: "主役" not in p["role"])   # v3vo: サビと Aメロの差が +0.8dB しかなかった
    def tune(x):
        mk = x["mark"].replace("!", "").replace("?", "").replace("~", "").replace("\\", ""); k = x["kind"]; L_ = x["len"]; up = x["prev"] is not None and x["midi"] > x["prev"]
        if k == "verse":                                     # A: 歩きながらのひとりごと。裏の短い音は弱く、句の終わりはそっと下げる
            if x["pos"] % 1: mk += "?"
            if x["tail"] and L_ >= 1.5: mk += "~"
            elif x["tail"] and L_ >= 1: mk += "\\"
        elif k == "pre":                                     # B: 言葉を練習する。上がる線は後半ほど強く、最後の「いおう」「なおす」はのばしてゆらす
            if x["head"]: mk += "!"
            if up and x["midi"] >= x["prev"] + 3: mk += "/"
            if x["tail"] and L_ >= 2: mk += "~"
        elif k == "chorus":                                  # サビ: 句の頭は強く、高い F#5 はしゃくって強く、最後ののばしはゆらす
            if x["midi"] >= 78: mk += "!/"
            elif x["head"]: mk += "!"
            elif L_ <= 0.25: mk += "?"
            if x["tail"] and L_ >= 2: mk += "~"
        elif k == "bridge":                                  # 落ちサビ: チャイムの前の迷い。全部を少し弱く、のばしはそっと
            mk += "?" if L_ <= 0.5 else ""
            if x["tail"] and L_ >= 1.5: mk += "~"
        return mk
    remark(path, S, tune)
    vocal_polish(path, S, {"verse": 8, "pre": 12, "chorus": 18, "bridge": 10, "outro": 10, "intro": 8, "solo": 8},
                 scoop=0.12, slash=0.4, vib_min_beats=1.5, vib_start=0.45, auto=0.55, breaths=0.0, head_fade=0.06)
    base = {"verse": -0.16, "pre": 0.0, "chorus": 0.1, "bridge": -0.2}
    dyn = []
    for n_, b0, L_, k_ in S.scenes:
        if k_ not in base: continue
        for q in range(0, L_, 2):
            st = (b0 + q) * S.beats; lift = (q / max(1, L_ - 1)) * (0.2 if k_ == "pre" else 0.06)
            dyn += [[st, base[k_] + lift - 0.06], [st + 3, base[k_] + lift + 0.06], [st + 7.5, base[k_] + lift]]
    js = load(path); js["vocals"][0]["dynamics"] = dyn; save(path, js)
    voice_by_scene(path, S, {}, default="clear")                                   # 1曲通してクリアの声
    harmony(path, S, [("サビ3", 0, 32, Key("D", "major", 4))], steps=2, vol=0.28)    # 最後のサビの前半だけ3度下のハモリ
    sing_ends(path, S, human=0.5)
    js = load(path)
    for v in js.get("vocals", []): v["debreath"] = 0.5; v["softCons"] = 0.0
    save(path, js)
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
