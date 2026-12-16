# U16-27「シャッターまで三秒」（仮）— ナガの曲の2回めの作り直し。2026-12-16 人間「もう1度一から作りましょう」→ 案を見せる →
#   人間「最初の音がまとまってなかったからだめにしたかな。」（ほどけた靴ひもはサビから全員で始まり、ドラム・ベース・ギター・ピアノが別々のリズムだった）
#   → 始まりは、スネアの「3・2・1」のあと、全員が同じリズムで同じ所を打つ「キメ」を3小節。そこから各自のリズムへ分かれる。
#   前の2曲（放課後のポケット・ほどけた靴ひも）の旋律・和音・構成・歌詞は使わない。辞書の曲調・新しいミックス・声の3つ重ね。
#   放課後、ふたりでプリ（写真のブース）を撮りに行く。変な顔でもいい。きみといるこの1枚が、いちばんの宝もの。
# 104・ハ長調。静けさ（B2）はベースとドラムと歌だけ（和音の楽器をなくす）。終わりは全員の和音 → スネアの「3・2」→「1」で全員がぴたりと止まる。
# 和音（自作）: サビは C → D7（II7 の明るさ）→ Fmaj7 → C → A♭ → B♭ → C（♭VI・♭VII で光がひらく）。後半は Am7 → D7 → Fmaj7 → Em7 → Dm7 → B♭7。
#   王道進行・50年代進行・カノン進行・ベースが半音で下がる並び（クラウン＆チャイム）・二次ドミナントの連鎖（ほどけた靴ひも）は使わない。
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
import nikke_tone as NT
VOCAL = _os.environ.get("VB_VOCAL") == "1"
PREVIEW = _os.environ.get("PREVIEW", "")
BPM = 104

S = Song("99", "u16-27-naga3", "シャッターまで三秒（仮）", "Three Seconds to Shutter", BPM, 4, "C", "major", "眠れない辞書の曲調の歌もの（104・ハ長調）")
NT.setup(S)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3

KIME = ["C", "Cadd9", "Ab/C", "Bb/C"]
RIFF = ["Cmaj7", "Bb6", "Fmaj7", "G7sus4"]
AC = ["C", "Dm7/C", "C", "Dm7/C", "Fmaj7", "Em7", "Dm7", "G7", "C", "Dm7/C", "Fmaj7", "G7sus4"]
BC = ["Am7", "Am7/G", "F#m7b5", "Fmaj7", "Em7", "A7", "Dm7", "G7sus4"]
CHO = ["C", "D7", "Fmaj7", "C", "Ab", "Bb", "C", "G7sus4", "Am7", "D7", "Fmaj7", "Em7", "Dm7", "Bb7", "C/G", "G7sus4"]
QUIET = ["Am7", "Am7", "Fmaj7", "G", "Am7", "Am7", "Dm7", "G7sus4"]
CH = {"始まり": KIME, "前奏": RIFF, "A1": AC, "B1": BC, "サビ1": CHO, "間奏": CHO[:12], "A2": AC[:8], "B2": QUIET, "サビ2": CHO,
      "ラスサビ": CHO[:15] + ["C"], "終わり": ["C", "C", "C"]}
if PREVIEW: CH = {k: v for k, v in CH.items() if k in PREVIEW.split(",")}
KIND = {"始まり": "intro", "前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "A2": "verse", "B2": "bridge",
        "サビ2": "chorus", "ラスサビ": "chorus", "終わり": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {0, 2, 4, 5, 7, 9, 11}

# ================= 旋律 =================
# サビ: 3つ刻んでから大きく跳ねる。A: 小刻みで言葉が多め（最後に休む）。B: 最後の音を長くのばして、ぐっとこらえる。B2: 低く言い聞かせる。
TC = {5: ["x:0.5 x:0.5 x:1 x:0.5 x:1.5", "R:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:1.5"], 6: ["x:0.5 x:0.5 x:0.5 x:1 x:0.5 x:1"],
      7: ["x:0.5 x:0.5 x:0.25 x:0.25 x:0.5 x:1 x:1", "R:0.5 x:0.5 x:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:1"]}
TA = {5: ["x:0.5 x:0.5 x:0.5 x:0.5 x:1 R:1"], 6: ["x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:1 R:1"],
      7: ["x:0.25 x:0.25 x:0.5 x:0.25 x:0.25 x:0.5 x:1 R:1", "R:0.5 x:0.5 x:0.25 x:0.25 x:0.5 x:0.25 x:0.25 x:1.5"],
      8: ["x:0.25 x:0.25 x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5 R:1"], 9: ["x:0.25 x:0.25 x:0.25 x:0.25 x:0.5 x:0.25 x:0.25 x:0.5 x:0.5 R:1"]}
TB = {5: ["x:0.5 x:0.5 x:0.5 x:0.5 x:2"], 6: ["x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:1.5"], 7: ["x:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:1.5"],
      8: ["x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:1"]}
TQ = {5: ["x:1 x:0.5 x:0.5 x:1 x:1"], 6: ["x:0.5 x:0.5 x:1 x:0.5 x:0.5 x:1"], 7: ["x:0.5 x:0.5 x:0.5 x:0.5 x:1 x:0.5 x:0.5"]}
def line(pitches, k, T):
    ps = pitches.split(); t = T[len(ps)]; tmpl = t[k % len(t)].split(); it = iter(ps); out = []
    for x in tmpl:
        a, d = x.split(":"); out.append(f"{next(it) if a == 'x' else 'R'}:{d}")
    return " ".join(out)
def mel(rows, T, seed=0): return [line(p, k + seed, T) for k, p in enumerate(rows)]
P_A1 = ["E4 E4 G4 E4 D4 C4 D4", "F4 F4 A4 G4 F4 D4 E4", "G4 G4 C5 B4 G4 E4 G4", "A4 G4 F4 D4 F4 G4",
        "A4 A4 C5 A4 G4 F4 E4", "G4 G4 B4 G4 E4 D4 E4 G4", "F4 A4 C5 A4 F4 D4 F4", "G4 B4 D5 B4 G4 F4 D4",
        "E4 G4 C5 B4 G4 E4", "F4 F4 A4 G4 F4 E4 D4 E4 F4", "A4 A4 C5 B4 A4 G4 F4 A4", "G4 A4 C5 D5 C5 A4 G4"]
P_B1 = ["C5 C5 B4 A4 G4 A4 C5", "B4 A4 G4 E4 A4", "A4 A4 C5 E5 C5 A4 F#4 A4", "G4 A4 C5 E5 F5 E5",
        "G4 G4 B4 D5 E5 B4", "A4 C#5 E5 C#5 A4 E5", "D5 E5 F5 E5 D5", "C5 D5 F5 D5 C5 D5"]
P_C = ["G4 G4 G4 E5 D5 C5", "D5 C5 A4 F#4 A4", "A4 A4 C5 E5 E5 D5 C5", "E5 D5 C5 G4 C5",
       "Eb5 Eb5 C5 Ab4 C5 Eb5 F5", "F5 D5 Bb4 C5 D5", "E5 E5 G4 C5 E5 D5 C5", "D5 F5 E5 D5 C5",
       "A4 A4 A4 E5 D5 C5", "F#4 A4 D5 C5 A4", "C5 C5 A4 F4 A4 C5 E5", "E5 D5 B4 G4 B4 D5",
       "F4 A4 D5 C5 A4", "D5 D5 F5 D5 Bb4 Ab4 Bb4", "G4 C5 E5 E5 F5 E5 D5", "E5 D5 C5 D5 C5"]
P_CL = P_C[:15] + ["D5 E5 F5 D5 E5"]
P_A2 = ["E5 E5 C5 G4 C5 D5 E5", "D5 D5 C5 A4 C5 D5 F5", "E5 C5 G4 E4 G4 C5 E5", "D5 C5 A4 F4 A4",
        "C5 C5 A4 F4 A4 C5 E5", "D5 D5 B4 G4 E4 G4 B4 D5", "A4 C5 D5 F5 D5 C5 A4", "G4 B4 D5 F5 D5"]
P_Q = ["A4 A4 C5 B4 A4 G4 E4", "E4 G4 A4 G4 E4", "F4 A4 C5 C5 A4 G4 F4", "G4 G4 B4 D5 B4 A4 G4",
       "A4 C5 E5 D5 C5 B4 A4", "E4 G4 A4 C5 B4 A4", "D5 D5 C5 A4 F4 A4 C5", "D5 B4 G4 A4 B4 D5"]
MEL = {"始まり": ["R:4"] * 4, "前奏": ["R:4"] * 4, "A1": mel(P_A1, TA), "B1": mel(P_B1, TB), "サビ1": mel(P_C, TC), "間奏": ["R:4"] * 12,
       "A2": mel(P_A2, TA, 1), "B2": mel(P_Q, TQ), "サビ2": mel(P_C, TC, 1), "ラスサビ": mel(P_CL, TC), "終わり": ["R:4"] * 3}
MEL = {k: v for k, v in MEL.items() if k in CH}
for _k, _v in MEL.items():
    assert len(_v) == len(CH[_k]), (_k, len(_v), len(CH[_k]))
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1].split("%")[0]) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)
_all = [midi(x.split(":")[0]) for v in MEL.values() for l in v for x in l.split() if not x.startswith("R")]
assert not _all or (57 <= min(_all) and max(_all) <= 78), (min(_all), max(_all))

CHO1 = ["さんにいちで", "わらおうよ", "へんなかおでも", "かまわない", "きょうのふたりを", "とじこめて", "ひかりのはこが", "またひらく",
        "さんにいちで", "はねようよ", "あしたのことは", "あしたでいい", "きみといる", "このいちまいが", "いちばんすきな", "たからもの"]
LYR = {"A1": ["えきびるのかど", "ほうかごのかぜ", "あまいにおいに", "きみがとまる", "さいふのなかみ", "ふたりでかぞえて", "はんぶんこする", "いちごのおかし",
              "きみのほおに", "しろいくもがひとつ", "ゆびさきでぬぐい", "わらいころげる"],
       "B1": ["おとなみたいと", "いわないで", "わたしはわたしの", "ままでいたい", "まだしらない", "あしたのいろ", "いまはただ", "ここにいたい"],
       "サビ1": CHO1, "サビ2": CHO1,
       "A2": ["らくがきぺんで", "なまえをかいて", "ほしとはなびら", "ちらかして", "わすれものなら", "またとりにこよう", "きみのてをひく", "かえりみち"],
       "B2": ["いつかとおくへ", "はなれても", "このいちまいが", "めじるしになる", "なきそうなとき", "みかえしてね", "わたしもそこで", "みているから"],
       "ラスサビ": CHO1[:15] + ["わたしたち"]}
def lyr_bars(n): return [j for j, l in enumerate(MEL[n]) if l != "R:4"]
BAD = []
for _k, _v in LYR.items():
    if _k not in MEL: continue
    bars = lyr_bars(_k); assert len(bars) == len(_v), (_k, len(bars), len(_v))
    for w, j in zip(_v, bars):
        if len(morae(w)) != sum(1 for x in MEL[_k][j].split() if not x.startswith("R")): BAD.append((_k, j, w, len(morae(w))))
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
assert not any(("しゃた" in w or "さんびょう" in w) for v in LYR.values() for w in v)
V = Voice(S, vol=0.17, delay=0.12, bright=0.0, patch="kfbSineLead", low=False)
def phrase(s, mode):
    out = []; first = True
    for x in s.split():
        m = _re.match(r"^([A-G][#b]?\d|R):([0-9.]+)(%\d+)?([!,_]?)$", x)
        if not m: out.append(x); continue
        n, L, vel, mk = m[1], float(m[2]), m[3] or "", m[4]
        if n == "R": out.append(x); continue
        if mode == "fan" and (first or L >= 1.5): mk = "!"
        out.append(f"{n}:{m[2]}{vel}{mk}"); first = False
    return " ".join(out)

# ================= 楽器（辞書の音色） =================
# 主役のシンセ（2026-12-16 人間「ちょっとシンセの音がゲームっぽいんだよね」）: 辞書の主役（modernLead＝単純な波形 ＋ 丸いパルス ＋ やまびこ）は、
#   パルスの波形とやまびこがゲームの音に聞こえる。LEADSET で、自作の新しいシンセ（kfbCoreReso・kfbPro*）に入れかえる。やまびこは使わず、空間系だけ（下の仕上げで付く）。
LEADSET = _os.environ.get("LEADSET", "")
_LS = {"core": (("主役（芯のあるシンセ）", "kfbCoreReso", 0.075, 5200), ("主役の重ね（声のようなシンセ）", "kfbProVoxLead", 0.035, 4200)),
       "saw": (("主役（ノコギリ波のリード）", "kfbProSawLead", 0.07, 5600), ("主役の重ね（重ねたノコギリ波）", "kfbProSupersaw", 0.03, 4800)),
       "vox": (("主役（声のようなシンセ）", "kfbProVoxLead", 0.075, 5000), ("主役の重ね（ガラスのプラック）", "kfbProGlassPluck", 0.04, 6500))}
if LEADSET:
    (r1, p1, v1, f1), (r2, p2, v2, f2) = _LS[LEADSET]
    LEAD = NT.Dual(S.track(r1, "lead", patch=p1, volume=v1, pan=0.0, reverb=0.3, fx=[{"type": "filter", "kind": "highpass", "freq": 160, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": f1, "q": 0.6}]),
                   S.track(r2, "lead", patch=p2, volume=v2, pan=0.0, reverb=0.3, fx=[{"type": "filter", "kind": "highpass", "freq": 220, "q": 0.6}, {"type": "filter", "kind": "lowpass", "freq": f2, "q": 0.6}]))
else: LEAD = NT.lead(S, lp=4800, bright=0.4)
KL, KR = NT.piano(S)
PAD = NT.pad(S)
BASS = NT.bass(S)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 2271), G2.Strummer(GR, S, 2272)
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.018, pan=0, reverb=0.3)
def simple(ch):
    m = _re.match(r"([A-G][b#]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    if "m7b5" in rest: return r + "dim"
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
    KL.bar(b, {"long": f"{N(r)}:4", "half": f"{N(r)}:2 {N(f)}:2"}[kind])
# キメ: 全員が同じ所を打つ（16分の 0・3・6・10・12 マス）。ギターは 3 マスめだけアップ
KIME_PAT = "x--x--x---x-x---"; KIME_ST = "D--u--D---D-D---"
KIME_K = "X..X..X...X.X..."
ST_24 = ("----D-------D-u-", "----D-u-----D---")                                 # A: 2拍と4拍に軽く
ST_8 = ("D-u-D-u-D-u-D-u-", "D-u-D---D-u-D-u-")
ST_LONG = ("D---------------", "D-------D-------")
BA = (("x-x-x--xx-x-x-x-", "0 2 4 2 4 0 2 4"), ("x-x--x-xx-x-x---", "0 4 2 0 2 4 0"))   # A: ベースが動く（歌の下を歩く）
BB = (("x---------------", "0"), ("x-------x-------", "0 0"))
BCH = (("x-x-x-x-x-x-x-x-", "0 0 0 0 4 0 2 a"), ("x-x-x-x-x--xx-x-", "0 0 4 0 0 2 0 4"))
BQ = (("x--x--x-x--x--x-", "0 0 4 0 2 0 a"), ("x--x--x-x-x-x-x-", "0 0 4 0 4 2 0 a"))   # B2: ベースとドラムだけで進む（はずむ）
LIB = Library(seed=2270)
DR = {}
def fitd(name, n, kind, **c):
    if name not in CH: return
    try: DR[name] = LIB.fit(n, kind=kind, bpm=BPM, sources=["GMD"], **c)
    except Exception: DR[name] = LIB.fit(n, kind=kind, bpm=BPM, **c)
fitd("前奏", 4, "verse"); fitd("A1", 12, "verse", dynamics="soft"); fitd("A2", 8, "verse", need_ride=True); fitd("B1", 8, "pre")
fitd("サビ1", 16, "chorus"); fitd("サビ2", 16, "chorus"); fitd("ラスサビ", 16, "chorus", dynamics="hard"); fitd("間奏", 12, "chorus", need_ride=True); fitd("B2", 8, "verse")
def crash(bar): return {**bar, "c": "c" + bar["c"][1:]}
def ohat(bar):
    h = list(bar["h"]) if bar.get("h") and bar["h"] != NO else list("x.x.x.x.x.x.x.x.")
    for k in (6, 14): h[k] = "o"
    return {**bar, "h": "".join(h)}
def kime(b, last=False):                                                     # 全員が同じリズム（ドラム・ベース・ギター2本・ピアノ・パッド）
    SL.tight = SR.tight = 7                                                  # キメは弦をほぼ同時に（かき鳴らしの幅 12〜28ms → 7ms）
    SL.bar(b, KIME_ST, sh_open(b), feel=16); SR.bar(b, KIME_ST, G2.triad(simple(S.chords[b]), None, top_lo=64, top_hi=76, groups=((2, 3, 4), (3, 4, 5))), feel=16)
    r = bnote(b); BASS.bar(b, grid(KIME_PAT, lambda i: r))
    pos = [k for k, c in enumerate(KIME_PAT) if c == "x"] + [16]
    def hits(note):                                                          # 打つ所で 8分の長さ、すき間は休み
        out = []
        for a_, b_ in zip(pos, pos[1:]):
            g = (b_ - a_) / 4; out.append(f"{note}:0.5"); out.append(f"R:{g - 0.5:g}") if g > 0.5 else None
        return " ".join(out)
    v = sorted(voice(S.chords[b], 67, len(KR)))
    for j, t in enumerate(KR): t.bar(b, hits(N(v[j])))
    put_bar(D, b, dict(k=KIME_K, s="......X.....X..." if not last else "......X.....XXXX", h=NO, t=NO, c="c..c..c...c.c..."))
    held(PAD, b, 64, "?:4"); SL.tight = SR.tight = None
RIFF_L = ["E6:0.5 G6:0.5 E6:0.25 D6:0.25 C6:0.5 G5:1 A5:0.5 C6:0.5", "D6:0.5 F6:0.5 D6:0.5 Bb5:0.5 G5:2", "A5:0.5 C6:0.5 F6:0.25 E6:0.25 C6:0.5 A5:1 G5:1", "F5:0.5 G5:0.5 C6:0.5 D6:0.5 F6:1 D6:1"]
SOLO = ["G5:0.5 G5:0.5 G5:0.5 E6:1 D6:0.5 C6:1", "F#5:0.5 A5:0.5 D6:1 C6:0.5 A5:0.5 F#5:1", "A5:0.5 C6:0.5 E6:0.25 F6:0.25 E6:0.5 C6:1 A5:1", "G5:0.75 C6:0.25 E6:1 D6:0.5 C6:0.5 G5:1",
        "Eb6:0.5 C6:0.5 Ab5:0.5 C6:0.5 Eb6:1 F6:1", "F6:0.5 D6:0.5 Bb5:1 C6:0.5 D6:0.5 F6:1", "E6:0.5 G5:0.5 C6:0.5 E6:0.5 G6:2", "F6:1 E6:0.5 D6:0.5 C6:2",
        "A5:0.5 A5:0.5 A5:0.5 E6:1 D6:0.5 C6:1", "F#5:0.5 A5:0.5 C6:0.5 D6:0.5 F#6:2", "F6:0.75 E6:0.25 C6:0.5 A5:0.5 F5:1 A5:1", "G5:0.5 B5:0.5 D6:0.5 E6:0.5 G6:1 R:1"]   # 4分以上にするため 4小節足す

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if VOCAL and n in LYR and ln != "R:4":
        V.bar(b, ln); LY.bar(b, ln, LYR[n][lyr_bars(n).index(i)])
    elif ln != "R:4":
        LEAD.bar(b, phrase(ln, "soft"))
    if n in DR: put_bar(D, b, DR[n][i])
    if n == "始まり":                                      # スネアの「3・2・1」→ 全員の「キメ」が3小節
        if i == 0: put_bar(D, b, dict(k=NO, s="X...X...X.......", h=NO, t=NO, c=NO))
        else: kime(b, last=(i == 3))
    elif n == "前奏":                                      # ここから各自のリズムへ。リードが短いフレーズをはずませる
        LEAD.bar(b, phrase(RIFF_L[i], "fan")); strum(b, ST_8[i % 2], ST_24[i % 2]); bline(b, *BA[i % 2]); kl(b, "half"); held(PAD, b, 64, "?:4")
        if i == 0: put_bar(D, b, crash(DR[n][0]))
    elif n in ("A1", "A2"):                                # ベースが動き、ギターは 2拍と4拍に軽く
        strum(b, None, ST_24[i % 2]); bline(b, *BA[i % 2])
        if n == "A2" or i >= 8: SL.bar(b, ST_24[(i + 1) % 2], sh_open(b), feel=8); held(PAD, b, 64, "?:4")
        if n == "A2": held(KR, b, 72, "R:1 ?:0.5, R:1.5 ?:0.5, R:0.5")
    elif n == "B1":                                        # のばして、ぐっとこらえる
        strum(b, ST_LONG[i // 4], ST_LONG[1] if i >= 4 else None); bline(b, *BB[i // 4]); kl(b, "long"); held(PAD, b, 64 + (i // 4) * 2, "?:4")
        if i == L - 2: RIS.bar(b, "C5:8")
    elif n in ("サビ1", "サビ2", "ラスサビ"):
        strum(b, ST_8[i % 2], ST_8[(i + 1) % 2]); bline(b, *BCH[i % 2]); kl(b, "half"); held(PAD, b, 66, "?:4"); held(KR, b, 69, "R:0.5 ?:1, R:0.5 ?:1 ?:1,")
        put_bar(D, b, ohat(DR[n][i]))
        if i in (0, 8): put_bar(D, b, crash(ohat(DR[n][i])))
        if i in (0, 8):                                    # 「さん に いち」で全員が同じ所を打つ（小さなキメ）
            put_bar(D, b, dict(k="X...X...X.....X.", s="X...X...X...X...", h="....x.x.x.x.o.x.", t=NO, c="c..............."))
    elif n == "間奏":
        LEAD.bar(b, phrase(SOLO[i], "fan")); strum(b, ST_8[i % 2], ST_8[(i + 1) % 2]); bline(b, *BCH[i % 2]); kl(b, "half"); held(PAD, b, 64, "?:4")
        put_bar(D, b, crash(DR[n][0]) if i == 0 else DR[n][i])
    elif n == "B2":                                        # 静けさ: ベースとドラムと歌だけ（和音の楽器をなくす）
        bline(b, *BQ[i % 2])
        put_bar(D, b, {**DR[n][i], "c": NO} if i < 7 else dict(k="X...X...X...X...", s="X.X.X.X.XXXXXXXX", h=NO, t="........1.2.3.4.", c=NO))
        if i == 6: RIS.bar(b, "C5:8")
    elif n == "終わり":                                    # 全員の和音 → スネアの「3・2」→「1」で全員がぴたりと止まる
        if i == 0:
            strum(b, "D---------------", "D---------------"); BASS.bar(b, f"{N(bnote(b))}:8"); held(PAD, b, 64, "?:8"); KL.bar(b, "C3:8")
            put_bar(D, b, dict(k="X...............", s="X...............", h=NO, t=NO, c="c..............."))
        if i == 2:
            put_bar(D, b, dict(k="........X.......", s="X...X...X.......", h=NO, t=NO, c="........c......."))
            SL.bar(b, "--------D-------", sh_open(b), feel=8); SR.bar(b, "--------D-------", sh_open(b), feel=8)
            BASS.bar(b, f"R:2 {N(bnote(b))}:0.5 R:1.5"); held(KR, b, 67, "R:2 ?:0.5 R:1.5")
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.desc = ("仮: 眠れない辞書の曲調の NIKKE の曲の15曲め（ナガ・2回めの作り直し）。104・ハ長調。スネアの 3・2・1 のあと、全員が同じ所を打つキメが3小節で始まる。"
          "A はベースが歌の下を歩き、ギターは2拍と4拍。B は長くのばしてこらえる。サビは 3つ刻んで跳ねる旋律、和音は II7 と ♭VI・♭VII で光がひらく。"
          "B2 はベースとドラムと歌だけ。終わりはスネアの 3・2 のあと、1 で全員がぴたりと止まる。自作")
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
FG = {"始まり": 2.0, "前奏": 2.1, "A1": 2.4, "B1": 2.25, "サビ1": 1.85, "間奏": 1.95, "A2": 2.25, "B2": 2.5, "サビ2": 1.85, "ラスサビ": 1.8, "終わり": 2.2}
FG = {k: v for k, v in FG.items() if k in CH}
FG.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("FG", "").split(",") if "=" in x)})
final_gain(path, FG)
if not PREVIEW: scene_gain(path, S, {"A1": 0.78, "A2": 0.82, "B2": 0.95, "間奏": 0.9, "始まり": 1.0, "前奏": 0.95, "サビ1": 1.24, "サビ2": 1.28, "ラスサビ": 1.38}, only=lambda p: "主役" not in p["role"])
if "間奏" in CH and not PREVIEW:                                                  # 間奏のリードが曲のいちばんの山にならないように（前のナガの曲で起きた）
    js = load(path); a0, aL = S.sc("間奏")[0], 12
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
# 音をまとめる（2026-12-16 人間「最初の音がまとまってなかった」）。測ったら、キメの所でドラムは ±5ms なのに、ギターは ±53ms・ピアノ ±31ms・ベースは平均 28ms おくれていた。
#   原因: ギターは弦ごと・ピアノと広がりは和音の音ごとに別のパートで、「人間らしいゆれ」が音ごとに別々にかかり、1つの和音がばらけていた。
#   → 和音の楽器はゆれのタイミングを 0 に（ギターのかき鳴らしの幅は Strummer が別に付けている）。ベースは立ち上がりが遅いので 22ms 早め、キックに合わせる。
js = load(path)
for p_ in js["parts"]:
    r = p_.get("role", "")
    if "ギター" in r or r.startswith("ピアノ") or "うしろの広がり" in r: p_["humanTiming"] = 0.0
    elif "ベース" in r: p_["humanTiming"] = 0.3; p_["pushMs"] = -22; p_["lockToKick"] = True
    elif p_.get("instrument") in ("kick", "snare", "hihat", "crash", "tom"): p_["humanTiming"] = 0.5      # ドラムのゆれは半分に（強さのゆれはそのまま）
save(path, js)
import tone_lib
tone_lib.apply(path, _os.environ.get("TONE"))
js = load(path)
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
