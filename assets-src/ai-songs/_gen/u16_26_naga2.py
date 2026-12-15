# U16-26「ほどけた靴ひも」（仮）— ナガの曲の作り直し。2026-12-16 人間「ちょっと一から作り直して」→ 新しい案を見せ、人間「良い」。
#   前の「放課後のポケット」（u16_25_naga.py）の旋律・和音・構成・歌詞は使わない。そのまま: 辞書の曲調・新しいミックス・声の3つ重ね。
#   頼られるのが好きなんじゃない。きみといる今が好きなだけ。世話をやくのは大人だからではなく、友だちが好きだから。
# 100・ト長調。サビから全員で始まり、終わりは A1 のギター1本に戻って主の和音で静かに終わる。静けさは歌とギター1本。
# 和音（自作）: サビは G → Em7 → A7 → Am7 → D7 … と、二次ドミナント（A7・E7・B7）でつないで明るくはずませる。14小節めに B♭7 の寄り道。
#   王道進行（IV-V-iii-vi）・50年代進行・カノン進行・ベースが下がる並び（クラウン＆チャイム・グレイブ）は使わない。
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
import nikke_tone as NT
VOCAL = _os.environ.get("VB_VOCAL") == "1"
PREVIEW = _os.environ.get("PREVIEW", "")
BPM = 100

S = Song("99", "u16-26-naga2", "ほどけた靴ひも（仮）", "Untied Laces", BPM, 4, "G", "major", "眠れない辞書の曲調の歌もの（100・ト長調）")
NT.setup(S)
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.32

CHO = ["G", "Em7", "A7", "Am7", "D7", "Bm7", "E7", "Cmaj7", "Am7", "D7sus4", "G", "B7/D#", "Em7", "Bb7", "Am7", "D7sus4"]
OPEN = CHO[:7] + ["D7sus4"]
RIFF = ["G", "Am7/G", "G", "Fadd9"]
AC = ["G", "Gmaj7/F#", "Em7", "Em7/D", "Cmaj7", "Am7", "Dsus4", "D", "G", "B7/F#", "Em7", "Em7/D", "Cmaj7", "C#m7b5", "D7sus4", "D7"]
BC = ["Am7", "Bm7", "Cmaj7", "D", "Am7", "Bm7", "Cmaj7", "D7sus4"]
QUIET = ["Em7", "Cmaj7", "Am7", "Bm7", "Em7", "Cmaj7", "Am7", "D7sus4"]
CH = {"始まり": OPEN, "前奏": RIFF, "A1": AC, "B1": BC, "サビ1": CHO, "間奏": CHO[:8], "A2": AC[:8], "B2": QUIET, "サビ2": CHO,
      "ラスサビ": CHO[:15] + ["D"], "終わり": ["G", "Am7/G", "G", "G"]}
if PREVIEW: CH = {k: v for k, v in CH.items() if k in PREVIEW.split(",")}
KIND = {"始まり": "chorus", "前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "A2": "verse", "B2": "bridge",
        "サビ2": "chorus", "ラスサビ": "chorus", "終わり": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {7, 9, 11, 0, 2, 4, 6}

# ================= 旋律 =================
# サビ: 1拍めの裏から跳ねて入る（前のナガの曲の「付点で頭から」、クラウンの「1拍休む」とは別の形）。A: 短い言葉を投げて最後に休む。
TC = {5: ["R:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:1.5"], 6: ["R:0.5 x:0.25 x:0.25 x:0.5 x:1 x:0.5 x:1"],
      7: ["R:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5 x:1", "R:0.5 x:0.5 x:0.25 x:0.25 x:0.5 x:1 x:0.5 x:0.5"],
      8: ["R:0.5 x:0.25 x:0.25 x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:1", "x:0.25 x:0.25 x:0.5 x:0.25 x:0.25 x:0.5 x:1 x:1"]}
TA = {5: ["x:0.5 x:0.5 x:0.5 x:0.5 x:1 R:1"], 6: ["x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 R:1", "R:1 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5"],
      7: ["x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 R:1", "x:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:1 x:1"],
      8: ["x:0.25 x:0.25 x:0.5 x:0.25 x:0.25 x:0.5 x:0.5 x:0.5 R:1"]}
TB = {6: ["x:0.5 x:0.5 x:0.5 x:0.5 x:1 x:1"], 7: ["x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:1"], 8: ["x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5 x:0.5"]}
TQ = {6: ["x:1 x:0.5 x:0.5 x:1 x:0.5 x:0.5"], 7: ["x:0.5 x:0.5 x:1 x:0.5 x:0.5 x:0.5 x:0.5"], 8: ["x:0.5 x:0.5 x:0.5 x:0.5 x:1 x:0.5 x:0.25 x:0.25"]}
def line(pitches, k, T):
    ps = pitches.split(); t = T[len(ps)]; tmpl = t[k % len(t)].split(); it = iter(ps); out = []
    for x in tmpl:
        a, d = x.split(":"); out.append(f"{next(it) if a == 'x' else 'R'}:{d}")
    return " ".join(out)
def mel(rows, T, seed=0): return [line(p, k + seed, T) for k, p in enumerate(rows)]
P_OPEN = ["B4 B4 D5 E5 F#5 E5 D5", "E5 D5 B4 G4 B4 D5 E5", "C#5 C#5 E5 C#5 B4 A4 G4", "A4 C5 E5 D5 C5 A4 C5",
          "F#5 E5 D5 C5 A4 C5 D5", "D5 D5 B4 A4 F#4 A4 B4", "G#4 B4 D5 E5 D5 B4 G#4 B4", "D5 C5 A4 C5 G4"]
P_C = ["B4 D5 D5 B4 D5 E5 D5", "G4 B4 E5 D5 B4 G4", "C#5 C#5 E5 C#5 A4 G4 A4 C#5", "E5 E5 D5 C5 A4 C5 E5",
       "F#5 E5 D5 C5 A4 C5 D5", "D5 D5 B4 A4 F#4 A4 B4", "G#4 B4 D5 E5 D5 B4 G#4 B4", "E5 D5 C5 B4 G4",
       "A4 C5 E5 E5 D5 C5 A4", "G4 A4 C5 D5 C5 A4", "D5 D5 E5 F#5 E5 D5 B4 D5", "D#5 F#5 E5 D#5 B4 F#4",
       "B4 B4 D5 E5 F#5 E5 D5", "D5 D5 F5 D5 Bb4 Ab4 Bb4", "C5 C5 E5 E5 D5 C5 A4 C5", "D5 C5 A4 C5 G4"]
P_CL = ["B4 D5 D5 E5 F#5 E5 D5 B4", "G4 B4 E5 D5 B4 E5", "C#5 E5 E5 C#5 A4 G4 A4 C#5", "E5 E5 D5 C5 A4 C5 E5"] + P_C[4:15] + ["D5 E5 D5 E5 F#5"]
P_A1 = ["D4 D4 G4 A4 B4 A4 G4", "F#4 G4 A4 B4 D5", "B4 B4 G4 E4 G4 A4 B4 D5", "D5 B4 A4 G4 E4 G4 A4",
        "E4 G4 C5 B4 G4 E4 G4", "A4 C5 E5 C5 A4 G4", "D4 G4 A4 G4 D4 E4 G4", "F#4 A4 D5 A4 F#4 A4",
        "G4 G4 B4 D5 B4 A4 G4 D4", "D#4 F#4 B4 A4 F#4 D#4", "E4 G4 B4 G4 E4 F#4 G4 B4", "D5 C5 B4 A4 G4 E4 D4",
        "C5 B4 G4 E4 G4 B4 C5", "G4 C#5 E5 C#5 G4 E4", "G4 A4 C5 D5 C5 A4", "F#4 A4 C5 D5 C5 A4"]
P_B1 = ["A4 A4 A4 A4 C5 B4 A4 G4", "B4 B4 B4 D5 E5 D5 B4", "C5 C5 C5 C5 E5 D5 C5", "D5 D5 D5 E5 F#5 E5 D5",
        "E5 E5 E5 C5 A4 C5", "D5 D5 D5 F#5 E5 D5 B4", "E5 E5 G4 B4 C5 E5", "D5 D5 E5 D5 C5 A4 D5"]
P_A2 = ["B4 B4 D5 B4 A4 G4 B4", "A4 B4 D5 E5 D5 B4 A4", "G4 B4 E5 E5 D5 B4 G4 B4", "A4 G4 E4 D4 E4 G4",
        "E5 E5 C5 B4 G4 B4 C5 E5", "E5 D5 C5 A4 G4 A4", "D5 C5 A4 G4 A4 C5 D5", "F#5 E5 D5 A4 F#4 A4 D5"]
P_Q = ["B4 B4 G4 E4 G4 A4 B4", "C5 B4 G4 E4 G4 B4 C5 E5", "E5 D5 C5 A4 C5 B4 A4", "F#4 A4 B4 D5 B4 A4",
       "E4 G4 B4 B4 A4 G4 F#4 E4", "G4 C5 E5 D5 C5 B4 G4", "A4 C5 E5 E5 D5 C5 B4 A4", "G4 A4 C5 D5 E5 D5 C5"]
MEL = {"始まり": mel(P_OPEN, TC), "前奏": ["R:4"] * 4, "A1": mel(P_A1, TA), "B1": mel(P_B1, TB), "サビ1": mel(P_C, TC), "間奏": ["R:4"] * 8,
       "A2": mel(P_A2, TA, 1), "B2": mel(P_Q, TQ), "サビ2": mel(P_C, TC, 1), "ラスサビ": mel(P_CL, TC), "終わり": ["R:4"] * 4}
MEL = {k: v for k, v in MEL.items() if k in CH}
for _k, _v in MEL.items():
    assert len(_v) == len(CH[_k]), (_k, len(_v), len(CH[_k]))
    for _j, _l in enumerate(_v): assert abs(sum(float(x.split(":")[1].split("%")[0]) for x in _l.split()) - 4) < 1e-6, (_k, _j, _l)
_all = [midi(x.split(":")[0]) for v in MEL.values() for l in v for x in l.split() if not x.startswith("R")]
assert 57 <= min(_all) and max(_all) <= 78, (min(_all), max(_all))

CHO1 = ["しゃがんでむすぶ", "きみのくつに", "きらきらのつめで", "ぴいすをしよう", "たよられるのが", "すきなんじゃない", "きみといるいまが", "すきなだけ",
        "ふたりでいれば", "こわくないよ", "はしりだすみちが", "ひかりになる", "ほどけたままで", "いいよとわらう", "きみといるいまが", "すきなだけ"]
LYR = {"始まり": ["ほどけたままで", "いいよとわらう", "きみのねぐせに", "あさひがとまる", "たよられるのが", "すきなんじゃない", "きみといるいまが", "すきなだけ"],
       "A1": ["みつめのかどで", "おいついた", "ねむそうなこえで", "おはようという", "わたしのほうが", "さきにわらう", "ならんだかげが", "ひとつになる",
              "かばんのそこには", "ばんそうこう", "あめだまふたつと", "おりたたみがさ", "かぜのにおいが", "きょうもあまい", "ぜんぶきみの", "ためじゃないよ"],
       "B1": ["おとなびてるねと", "いわれるたびに", "ちがうのそれは", "ただすきなだけ", "おなじそらを", "みあげていたい", "ねえきいてる", "ねえわらおうよ"],
       "サビ1": CHO1, "サビ2": CHO1,
       "A2": ["あまいものには", "めがないきみと", "あたらしいみせの", "れつにならぶ", "しゃしんをとるのは", "いつもわたし", "ふたりでうつる", "いちまいがすき"],
       "B2": ["いつかだれかが", "きみのてをとるひ", "わたしはちゃんと", "わらえるかな", "こたえのかわりに", "ゆびきりしよう", "そのひがくるまで", "となりにいるね"],
       "ラスサビ": ["むすびめほどけて", "またむすんで", "なんどでもいいよ", "そばにいるから"] + CHO1[4:]}
def lyr_bars(n): return [j for j, l in enumerate(MEL[n]) if l != "R:4"]
BAD = []
for _k, _v in LYR.items():
    if _k not in MEL: continue
    bars = lyr_bars(_k); assert len(bars) == len(_v), (_k, len(bars), len(_v))
    for w, j in zip(_v, bars):
        if len(morae(w)) != sum(1 for x in MEL[_k][j].split() if not x.startswith("R")): BAD.append((_k, j, w, len(morae(w))))
assert not BAD, BAD
assert not any(("っ" in w or "ー" in w) for v in LYR.values() for w in v)
assert not any(("くつひも" in w) for v in LYR.values() for w in v)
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
LEAD = NT.lead(S, lp=4800, bright=0.4)
KL, KR = NT.piano(S)
PAD = NT.pad(S)
BASS = NT.bass(S)
GL, GR = NT.guitars(S)
SL, SR = G2.Strummer(GL, S, 2261), G2.Strummer(GR, S, 2262)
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
ST_A = ("D-u-D-u-D-------", "--u-D-u---u-D---", "D---D-u-D-u-----", "D-u-----D-u-D-u-")   # A: 8分のかき鳴らしを、ときどき止める（見本1の考え方）
ST_8 = ("D-u-D-u-D-u-D-u-", "D-u-D---D-u-D-u-")
ST_RISE = ("D-------D-------", "D---D---D---D---", "D-u-D-u-D-u-D-u-", "D-u-D-u-D-u-D-u-")
ARP = ("0-2-1-3-2-4-3-1-", "0---3-2-4---2-1-", "1-0-3-2-4-3-2---")                      # 静けさ: ギター1本のつま弾き（上下になぞるだけにしない）
BA = (("x-------x-----x-", "0 0 4"), ("x-----x---x-----", "0 4 0"))
BB = (("x---x---x---x---", "0 0 0 0"), ("x-x-x-x-x-x-x-x-", "0 0 0 0 0 0 4 2"))
BCH = (("x-x-x-x-x-x-x-x-", "0 0 0 4 0 0 2 a"), ("x-x-x-x-x--xx-x-", "0 0 4 0 2 0 0 4"))
LIB = Library(seed=2260)
DR = {}
def fitd(name, n, kind, **c):
    if name not in CH: return
    try: DR[name] = LIB.fit(n, kind=kind, bpm=BPM, sources=["GMD"], **c)
    except Exception: DR[name] = LIB.fit(n, kind=kind, bpm=BPM, **c)
fitd("始まり", 8, "chorus"); fitd("前奏", 4, "verse"); fitd("A1", 16, "verse", dynamics="soft"); fitd("A2", 8, "verse", need_ride=True); fitd("B1", 8, "pre")
fitd("サビ1", 16, "chorus"); fitd("サビ2", 16, "chorus"); fitd("ラスサビ", 16, "chorus", dynamics="hard"); fitd("間奏", 8, "chorus", need_ride=True)
def crash(bar): return {**bar, "c": "c" + bar["c"][1:]}
def ohat(bar):                                                                     # サビ: 2・4拍めの裏をオープンのハイハットに
    h = list(bar["h"]) if bar.get("h") and bar["h"] != NO else list("x.x.x.x.x.x.x.x.")
    for k in (6, 14): h[k] = "o"
    return {**bar, "h": "".join(h)}
RIFF_L = ["D6:0.5 B5:0.5 G5:0.5 A5:0.5 B5:1 D6:1", "C6:0.5 A5:0.5 E5:0.5 G5:0.5 A5:2", "B5:0.5 D6:0.5 G6:1 F#6:0.5 E6:0.5 D6:1", "C6:0.75 A5:0.25 F5:1 G5:1 A5:1"]
SOLO = ["B5:0.5 D6:0.5 G6:1 F#6:0.5 D6:0.5 B5:1", "G5:0.5 B5:0.5 E6:1 D6:0.5 B5:0.5 G5:1", "C#6:0.75 E6:0.25 A5:1 G5:0.5 E5:0.5 C#6:1", "C6:0.5 E6:0.5 A6:1 G6:0.5 E6:0.5 C6:1",
        "F#6:1 E6:0.5 D6:0.5 C6:1 A5:1", "D6:0.5 B5:0.5 F#5:0.5 A5:0.5 B5:2", "G#5:0.5 B5:0.5 D6:0.5 E6:0.5 G#6:1 E6:1", "E6:1 D6:0.5 C6:0.5 B5:1 G5:1"]

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    ln = MEL[n][i]
    if VOCAL and n in LYR and ln != "R:4":
        V.bar(b, ln); LY.bar(b, ln, LYR[n][lyr_bars(n).index(i)])
    elif ln != "R:4":
        LEAD.bar(b, phrase(ln, "soft"))
    if n in DR: put_bar(D, b, DR[n][i])
    if n in ("始まり", "サビ1", "サビ2", "ラスサビ"):              # サビ: 全員。オープンのハイハット・ベースの8分・ピアノの裏
        strum(b, ST_8[i % 2], ST_8[(i + 1) % 2]); bline(b, *BCH[i % 2]); kl(b, "half"); held(PAD, b, 66, "?:4"); held(KR, b, 69, "R:0.5 ?:1, R:0.5 ?:1 ?:1,")
        put_bar(D, b, ohat(DR[n][i]))
        if i in (0, 8): put_bar(D, b, crash(ohat(DR[n][i])))
        if n == "ラスサビ" and last: put_bar(D, b, dict(k="X.......X...X...", s="....X...X.X.XXXX", h=NO, t="........1.2.3.4.", c="c..............."))
    elif n == "前奏":                                      # ギターのリフをリードが歌う
        LEAD.bar(b, phrase(RIFF_L[i], "fan")); strum(b, ST_8[i % 2], ST_A[i % 4]); bline(b, *BA[i % 2]); kl(b, "half")
        if i == 0: put_bar(D, b, crash(DR[n][0]))
    elif n in ("A1", "A2"):                                # かき鳴らしを、ときどき止める
        strum(b, ST_A[i % 4], ST_A[(i + 2) % 4] if (n == "A2" or i >= 8) else None); bline(b, *BA[i % 2]); kl(b, "long" if i % 4 < 2 else "half")
        if n == "A2" or i >= 8: held(PAD, b, 64, "?:4")
        if n == "A2": held(KR, b, 72, "R:2 ?:1, R:1")
    elif n == "B1":                                        # 同じ音のくり返しから、ぐっと上がる
        strum(b, ST_RISE[i // 2], ST_RISE[min(3, i // 2)] if i >= 2 else None); bline(b, *BB[0 if i < 4 else 1]); kl(b, "half"); held(PAD, b, 64 + (i // 4) * 2, "?:4")
        if i == L - 2: RIS.bar(b, "C5:8")
    elif n == "間奏":
        LEAD.bar(b, phrase(SOLO[i], "fan")); strum(b, ST_8[i % 2], ST_8[(i + 1) % 2]); bline(b, *BCH[i % 2]); kl(b, "half"); held(PAD, b, 64, "?:4")
        put_bar(D, b, crash(DR[n][0]) if i == 0 else DR[n][i])
    elif n == "B2":                                        # 静けさ: 歌とギター1本（音の種類を減らす）→ 最後の2小節でドラムとベースが戻る
        SR.arp(b, ARP[i % 3], sh_open(b))
        if i >= 6:
            bline(b, *BB[i - 6]); held(PAD, b, 64, "?:4"); SL.bar(b, ST_RISE[i - 4], sh_open(b), feel=8)
            put_bar(D, b, [dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.x.x.x.x.", t=NO, c=NO), dict(k="X...X...X...X...", s="X.X.X.X.XXXXXXXX", h=NO, t="........1.2.3.4.", c=NO)][i - 6])
            if i == 6: RIS.bar(b, "C5:8")
    elif n == "終わり":                                    # また朝に戻る: A1 のギター1本で静かに、主の和音で終わる
        if i < 3: SL.bar(b, ST_A[i], sh_open(b), feel=8)
        else: SL.bar(b, "D---------------", sh_open(b), feel=8)
for _st in (SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.desc = ("仮: 眠れない辞書の曲調の NIKKE の曲の15曲め（ナガ・作り直し）。100・ト長調。サビから全員で始まり、ギターのリフをリードが歌う前奏へ。"
          "A はかき鳴らしをときどき止め、B は同じ音のくり返しから上がる。サビは二次ドミナントでつなぐ明るい和音。B2 は歌とギター1本。"
          "終わりは A1 のギター1本に戻って、主の和音で静かに終わる。自作")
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
FG = {"始まり": 1.9, "前奏": 2.1, "A1": 2.4, "B1": 2.2, "サビ1": 1.85, "間奏": 1.95, "A2": 2.25, "B2": 2.6, "サビ2": 1.85, "ラスサビ": 1.8, "終わり": 2.6}
FG = {k: v for k, v in FG.items() if k in CH}
FG.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("FG", "").split(",") if "=" in x)})
final_gain(path, FG)
if not PREVIEW: scene_gain(path, S, {"A1": 0.8, "A2": 0.84, "B2": 0.9, "間奏": 0.92, "始まり": 1.15, "サビ1": 1.22, "サビ2": 1.26, "ラスサビ": 1.32}, only=lambda p: "主役" not in p["role"])
if "間奏" in CH and not PREVIEW:                                                  # 間奏のリードが曲のいちばんの山にならないように（前のナガの曲で起きた）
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
