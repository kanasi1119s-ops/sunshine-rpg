# WF 01「口笛は改札をすり抜けて」（仮）The Whistle Slips Through the Gate — インスト。アニメ調のキュートコアロック。200・イ短調寄り（最後のサビは半音上）。約4分20秒。
# 2026-12-03 人間「別の曲でこの録音を使って曲をアレンジしてインスト曲を作って」（録音 ec645d89-_____4.m4a・1分26秒・口笛のような澄んだ音）
#   → 同日「ジャズはやめて欲しいな。アニメ調のコアキュートロックにして。」（ジャズファンクの v1 は使わない）
# 録音を調べたこと: イ短調寄り（ずれ +0.2 半音）。半音でゆれる飾りの音（ド→ド♯、ラ♯→ラ）。「レ・ミ・ミ・ド（♯）・ラ・ソ♯・ラ」の形が約2.4秒ごとにくり返す。
#   下の節は、録音を音に起こして（pyin・ずれを直して・ならして）16分にそろえたもの（100 BPM の1小節ぶん）。
#   この曲は 200 BPM なので、長さを2倍にして「1つの節＝2小節」で置く（録音と同じ速さのまま、ロックの速いノリに乗る）。半音のゆれはそのまま残す（この曲だけの音）。
#   O1・O2＝録音の0〜6秒（出だし）／M1・M2＝6〜10秒／H1〜H4＝くり返す節（フック）／L1・L2＝17〜20秒の長くのばす節。
# 物語: 誰もいない朝の駅で、だれかが口笛を吹きはじめる → 街が動き出す → 人ごみをすり抜ける → 赤信号で止まる → 改札をすり抜けて走る
#   → 口笛とギターのおいかけっこ → ホームでひと息 → 電車が出る（半音上がる）→ ドアが閉まり、口笛だけが残る。
# この曲だけのもの: 録音の口笛の旋律（半音でひっかかる飾りの音）がそのまま主題。和音は「フックの最後のラ」を、短調・長調・7度の和音で毎回ちがう色にする。
# 主役の音: 澄んだ電子の笛（kfbDreamLead。フルート・オカリナの音は使わない＝人間 2026-11-11）。
# ギター: 見本の39番（crystal のクリーン・コーラスなし。人間 2026-12-03「ギターは参考の39番を使って」）で、Lギター・Rギター（和音のかき鳴らし）＋単音のギター。
# 学び（2026-12-03）を最初から: チャンネル15まで（和音は pan をそろえる）／前奏は場面の音量で持ち上げない／口笛の役割名に「リード」「旋律」を入れない（半音の飾りを直されないように）。
from kp10_lib import *
import gtr2_lib as G2
import os as _os, random as _rnd, re as _re
VOCAL = False

S = Song("90", "kuchibue", "口笛は改札をすり抜けて（仮）", "The Whistle Slips Through the Gate", 200, 4, "A", "minor", "キュートコアロック（インスト・人間の録音から）")
S.kit = "crocell-punch"; S.flags = "--bass finger --ref-tone glossy-jrock " + S.flags + " --space room --space-wet 0.08"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"]
def tp(ch, n):
    def one(c):
        m = _re.match(r"([A-G][#b]?)(.*)", c); return NAMES[(PCX[m[1]] + n) % 12] + m[2]
    return "/".join(one(c) if k == 0 else NAMES[(PCX[c] + n) % 12] for k, c in enumerate(ch.split("/")))

# 和音（フックの「ラ」に、毎回ちがう色）
HK = ["Dm9", "Ammaj7", "Fmaj7", "Amaj7", "Gm9", "Ammaj7/E", "Bbmaj7#11", "A"]                 # 前奏・走り出し・静けさ
CH = ["Bbmaj7", "A", "Dm9", "Ammaj7", "Gm9", "A", "Fmaj7", "A7b9"]                          # サビ（同じ節に別の和音。リディアの明るさ）
VA = ["C#m9", "Fmaj7", "Emaj7", "G#7#9"]                                                    # A（出だしの節。ド♯短調から長3度下へ）
VB = ["Am9", "E7#9", "C#m7", "Amaj9"]                                                       # B
IL = ["A7", "Ebmaj7", "Bbmaj7", "A", "Bbmaj7", "A", "Fmaj7", "E7"]                          # 間奏（口笛とギターのおいかけっこ）
SC = []
def scene(name, n, kind, chs): assert len(chs) == n, (name, n, len(chs)); SC.append(name); S.scene(name, n, kind, chs)
scene("始まり", 8, "intro", HK)
scene("走り出し", 16, "drop", HK * 2)
scene("A1", 16, "verse", VA * 4)
scene("B1", 8, "pre", VB * 2)
scene("サビ1", 24, "chorus", CH * 3)
scene("つなぎ", 8, "drop", HK)
scene("A2", 16, "verse", VA * 4)
scene("B2", 8, "pre", VB * 2)
scene("サビ2", 24, "chorus", CH * 3)
scene("間奏", 24, "solo", IL * 3)
scene("静けさ", 16, "bridge", [c for c in HK for _ in (0, 1)])
scene("落ち", 8, "pre", VB * 2)
scene("溜め", 4, "break", ["Bbmaj7", "Bbmaj7", "E7#9", "E7#9"])
scene("最後のサビ", 24, "chorus", [tp(c, 1) for c in CH * 3])
scene("終わり", 10, "outro", [tp(c, 1) for c in HK] + ["Bb", "Bb"])

D = S.drumkit(); LY = Lyrics(S); NO = "." * 16
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# ================= 録音から起こした節（100 BPM の1小節ぶん。半音のゆれも残す）=================
O1 = "D#6:0.25 E6:0.5 D#6:0.25 C#6:0.5 G#5:0.5 B5:0.25 A#5:0.25 B5:0.25 C6:0.75 C#6:0.5"
O2 = "B5:0.25 A#5:0.25 D#6:0.25 E6:0.75 B5:0.25 C6:0.5 A#5:0.25 G#5:0.5 B5:0.5 A5:0.25 G#5:0.25"
M1 = "F#6:0.25 F6:0.25 E6:0.5 E6:0.5 C6:0.25 C6:0.5 A#5:0.25 G#5:0.25 G5:0.25 A#5:0.5 B5:0.5"
M2 = "R:0.5 G#5:0.5 B5:0.5 B5:0.5 C#6:0.5 A5:1.5"
H = ["D6:0.25 E6:0.25 E6:0.5 R:0.25 C6:0.25 C#6:0.5 A5:0.5 G#5:0.5 A#5:0.25 A5:0.75",
     "E6:0.25 F6:0.25 E6:0.5 E6:0.25 C6:0.25 C#6:0.5 A5:0.5 G#5:0.5 A#5:0.5 A5:0.5",
     "F6:0.25 E6:0.25 C#6:0.5 D6:0.5 A#5:0.25 G5:0.25 A5:0.75 G#5:0.25 A5:1",
     "F6:0.25 E6:0.25 C6:0.5 C#6:0.25 B5:0.25 A#5:0.5 A5:0.5 A#5:0.5 A5:1"]
L1 = "C#6:0.25 C#6:0.25 E6:0.25 G6:0.25 D#6:0.5 C#6:0.5 A#5:2"
L2 = "A#5:0.5 A5:0.25 A#5:0.25 A#5:0.25 B5:0.25 G#5:0.5 A5:0.5 G#5:0.5 A5:1"


def ph(tr, b, s, k=2, t=0, cut=None):
    """録音の節を k 倍の長さで b 小節めから置く（k=2 で2小節）。t は半音ずらし。cut は拍で途中まで"""
    out, tot = [], 0.0
    for x in s.split():
        n, d = x.split(":"); d = float(d) * k
        if cut is not None and tot + d > cut + 1e-6: d = cut - tot
        if d <= 1e-6: break
        out.append(f"R:{d:g}" if n == "R" else f"{N(midi(n) + t)}:{d:g}"); tot += d
    tr.bar(b, " ".join(out))


# ================= 音色（12 チャンネル）=================
WH = S.track("口笛の主題（澄んだ電子の笛の音）", "lead", patch="kfbDreamLead", volume=0.085, pan=0.0, reverb=0.22, fx=[LP(6500), DL(0.75, 0.1, 0.2)])
BASS = S.track("指弾きのベース", "bass", **{**rock_bass_spec(0.2), "ampDrive": 0.3})
C39 = lambda v, pn, **k: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "noScoop": True, **k}   # 人間「ギターは参考の39番を使って」（crystal のクリーン。diGuitar は掛けない）
GL = [S.track(f"Lギター{i + 1}弦め", "guitar", **C39(0.17, -0.55)) for i in range(6)]
GR = [S.track(f"Rギター{i + 1}弦め", "guitar", **C39(0.17, 0.55)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 9001), G2.Strummer(GR, S, 9002)
for _st in (SL, SR): _st.gap = 0.0
LG = S.track("単音のギター（主題の相方・39番）", "guitar", **C39(0.3, 0.1, reverb=0.15, fx=[{"type": "delay", "beats": 0.75, "mix": 0.12, "feedback": 0.22}]))
SAW = [S.track(f"キラキラの和音{i + 1}", "keys", patch="kfbSupersawWide", volume=0.022, pan=0, reverb=0.3, fx=[LP(7000)]) for i in range(4)]
BEL = S.track("鈴の分散和音", "lead", patch="kfbBrightBells", volume=0.028, pan=-0.22, reverb=0.3, fx=[DL(0.75, 0.15, 0.25)])
CHOP = S.track("声のかけら（グリッチ）", "lead", patch="kfbChopAh", volume=0.045, pan=0.22, reverb=0.15)
PIA = [S.track(f"ピアノの和音{i + 1}", "piano", volume=0.06, pan=-0.05, reverb=0.35) for i in range(4)]
FX = S.track("効果音（逆回しのふくらみ）", "guitar", patch="kfbReverseSwell", volume=0.035, pan=0, reverb=0.3, modulate=False)


def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")


TRI = [None]
def gtr(b, pl, pr=None, feel="down", left=True, right=True):
    c = simple(S.chords[b]); lo = G2.low_shape(c, with_third=True); TRI[0] = G2.triad(c, TRI[0], top_lo=64, top_hi=72, groups=((2, 3, 4), (3, 4, 5)))
    if left: SL.bar(b, pl, lo, feel=feel)
    if right: SR.bar(b, pr or pl, TRI[0], feel=feel)


def garp(b, pat):
    c = simple(S.chords[b]); sh = G2.open_shape(c) or G2.low_shape(c, with_third=True); SR.arp(b, pat, sh)


def chords(tr, b, pat, c, n=None): chord_tracks(S, tr, b, pat, c, n)
def broot(ch, lo=28):
    if "/" in ch: pc = PCX[ch.split("/")[1]]; return lo + ((pc - lo) % 12)
    return low_root(ch, lo)


def bells(b, pat="x.x.x.x.x.x.x.x.", up=True):
    v = sorted(voice(S.chords[b], 76, 4)); seq = v + v[::-1][1:-1] if up else v[::-1] + v[1:-1]
    it = iter(seq * 8); BEL.bar(b, grid(pat, lambda i: next(it)))


# ================= ベース =================
def bass(b, kind, i=0):
    ch = S.chords[b]; r = broot(ch); nx = broot(S.chords[min(b + 1, S.nb - 1)]); ap = nx - 1 if abs(nx - 1 - r) <= 7 and nx - 1 != r else nx + 1
    P = {"drive": [f"{N(r)}:0.5! {N(r)}:0.5 {N(r)}:0.5 {N(r)}:0.5 {N(r)}:0.5! {N(r)}:0.5 {N(r + 12)}:0.5 {N(r + 7)}:0.5",
                   f"{N(r)}:0.5! {N(r)}:0.5 {N(r)}:0.5 {N(r + 12)}:0.5 {N(r)}:0.5! {N(r)}:0.5 {N(r + 7)}:0.5 {N(ap)}:0.5"],
         "verse": [f"{N(r)}:1.5! {N(r)}:0.5 R:0.5 {N(r + 12)}:0.5 {N(r + 7)}:1", f"{N(r)}:1! R:0.5 {N(r)}:0.5 {N(r + 10 if 'm' in simple(ch) else r + 11)}:1 {N(ap)}:1"],
         "half": [f"{N(r)}:3! {N(r + 7)}:1", f"{N(r)}:2! {N(r + 12)}:1 {N(ap)}:1"],
         "whole": [f"{N(r)}:4", f"{N(r)}:4"],
         "push": [f"{N(r)}:0.5! {N(r)}:0.5 R:0.5 {N(r)}:0.5 {N(r + 12)}:0.5 R:0.5 {N(r + 7)}:0.5 {N(ap)}:0.5",
                  f"{N(r)}:0.5! R:0.5 {N(r)}:0.5 {N(r + 7)}:0.5 {N(r + 12)}:0.5 {N(r + 10)}:0.5 {N(r + 7)}:0.5 {N(ap)}:0.5"]}[kind]
    BASS.bar(b, P[i % 2])


# ================= ドラム =================
LIB = Library(seed=9001); TR = _rnd.Random(9001)
GR_ = {
    "two": [dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.......X...x...", s="....X.......X..o", h="x.x.x.x.x.x.x.xO")],
    "beat": [dict(k="X.....x.X.x.....", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.....x.X.....x.", s="....X..o....X...", h="x.x.x.x.x.x.x.xO")],
    "ride": [dict(k="X.....x.X.x.....", s="....X..o....X...", h=NO, c="r.r.u.r.r.r.u.r."), dict(k="X.....x...x.X...", s="....X.......X.o.", h=NO, c="r.r.u.r.r.r.u.r.")],
    "disco": [dict(k="X...X...X...X...", s="....X.......X...", h="..O...O...O...O."), dict(k="X...X...X...X...", s="....X.......X..o", h="..O...O...O.x.O.")],
    "light": [dict(k="X.......X.......", s="....x.......x...", h="x.x.x.x.x.x.x.x."), dict(k="X.......X...x...", s="....x.......x..o", h="x.x.x.x.x.x.x.x.")],
    "half": [dict(k="X.........x.....", s="........X.......", h="x...x...x...x..."), dict(k="X.....x...x.....", s="........X.....o.", h="x...x...x...x...")],
    "rim": [dict(k="X...............", s=NO, h=NO, c="r...r...r...r..."), dict(k="X.......x.......", s=NO, h=NO, c="r...r...r...r...")],
}
LIN8 = ["SK1KSK4K", "1K2K4KSN", "SS1K22K4", "SKS1K2K4", "1S2S4KKN"]
LIN4 = ["SK1K", "1K4K", "SS4K", "K2K4", "S1S4"]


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


def drum(b, kind, i, fill=None, crash_=False):
    g = GR_[kind][i % 2]; bar = {"k": g["k"], "s": g["s"], "h": g["h"], "t": NO, "c": g.get("c", NO)}
    if fill == "lin4": put_lin(bar, TR.choice(LIN4))
    elif fill == "lin8": put_lin(bar, TR.choice(LIN8))
    elif fill == "toms": bar.update(k=bar["k"][:8] + "X.......", s=bar["s"][:8] + "........", h=bar["h"][:8] + "........", t="........1.1.3.4.", c=bar["c"][:8] + "........")
    elif fill == "kime": bar.update(k="X..X..X...X.X...", s="X..X..X...X.X...", h=NO, t=NO, c="c..s..c...n.c...")
    elif fill == "gmd":
        gm = LIB.gmd_fill_bar(bpm=200, energy=(0.55, 1.0))
        if gm: bar.update({k: gm[k] for k in "kshtc"})
        else: put_lin(bar, TR.choice(LIN8))
    if crash_: bar["c"] = "C" + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)


def fills_for(i, L, quiet=False):
    if i == L - 1: return ("toms", "gmd", "lin8", "kime")[TR.randrange(4)] if not quiet else "lin4"
    if i % 8 == 7: return ("gmd", "lin8", "toms")[TR.randrange(3)] if not quiet else "lin4"
    if i % 4 == 3 and not quiet: return ("lin4", None, "lin4")[TR.randrange(3)]
    return None


# ================= 単音のギター（自作の返し・間奏で口笛に答える）=================
ANS = ["D5:0.5 F5:0.5 A5:1 A#5:0.5 A5:0.5 F5:1", "E5:0.5 C#5:0.5 E5:0.5 A5:1.5 G#5:0.5 A5:0.5",
       "C5:0.5 E5:0.5 A5:0.5 C6:1 B5:0.5 A5:0.5 E5:0.5", "G#5:1.5 F5:0.5 D5:0.5 B4:0.5 G#4:1",
       "F5:0.25 G5:0.25 A5:0.5 D6:1 C6:0.5 A5:0.5 G5:0.5 F5:0.5", "E5:1 C#5:0.5 E5:0.5 G#5:0.5 A5:1.5",
       "A5:0.5 G5:0.5 E5:0.5 C5:0.5 E5:1 G5:0.5 A5:0.5", "B5:1 G#5:1 E5:0.5 D5:0.5 B4:1"]

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, k = S.scene_of(b); last = i == L - 1; ch = S.chords[b]
    if n == "始まり":                                   # 誰もいない駅: 口笛と、右のギターが2小節に1回のばすだけ
        if i % 2 == 0: ph(WH, b, H[i // 2])
        if i % 2 == 0: gtr(b, "D---------------", left=False)                   # のばす和音と、ほどいた和音をかわりばんこに
        elif not last: garp(b, ("0-1-2-3-2-1-2-3-", "0-2-1-3-2-4-3-1-")[(i // 2) % 2])
        if last: SR.bar(b, "D-------........", TRI[0], feel="down"); D.tom(b, "C4:0.5! C4:0.5 A3:0.5 A3:0.5 F3:0.5! F3:0.5 D3:0.5! D3:0.5!"); D.set(b, "....X...X.X.X.X.", NO, NO)
    elif n in ("走り出し", "つなぎ"):                    # 街が動き出す: 全員。2ビートで前へ
        j = i % 8
        if j % 2 == 0: ph(WH, b, H[j // 2])
        if n == "走り出し" and i >= 8 and j % 2 == 0: ph(LG, b, H[j // 2], t=-12)
        gtr(b, ("D-d-d-D-d-d-D-d-", "D-d-D-d-D-d-D-d-")[i % 2], ("D-d-D-d-D-d-D-d-", "D-d-d-D-d-d-D-d-")[i % 2])
        chords(SAW, b, "x-------x-------" if n == "走り出し" else "x-----x-----x---", 66)
        if i >= 8 or n == "つなぎ": bells(b, up=i % 2 == 0)
        bass(b, "drive", i); drum(b, "two" if n == "走り出し" else "beat", i, fill=fills_for(i, L), crash_=i % 8 == 0)
        if n == "つなぎ" and last: FX.bar(b, "R:1 C5:3")
    elif n in ("A1", "A2"):                              # 人ごみをすり抜ける: ギターは間を空けて、口笛は出だしの節
        if i % 2 == 0: ph(WH, b, (O1, O2)[(i // 2) % 2])
        gtr(b, ("D-------d-d-D---", "D-----d-D-------")[i % 2], ("D---------d-D---", "D-------D-----d-")[i % 2], left=not (n == "A1" and i < 8))
        if n == "A2":
            bells(b, "x...x...x...x...", up=i % 2 == 0)
            if i % 4 == 2: LG.bar(b, ("R:2 G#5:0.5 B5:0.5 C#6:1", "R:2 E5:0.5 G#5:0.5 B5:1")[(i // 4) % 2])          # 口笛の句のすきまに、ひとこと
        bass(b, "verse", i); drum(b, "light" if (n == "A1" and i < 8) else "disco" if n == "A1" or i < 8 else "beat", i, fill=fills_for(i, L), crash_=i == 0)
    elif n in ("B1", "B2"):                              # 赤信号: ハーフタイム、休符で止まる
        if i % 2 == 0: ph(WH, b, (M1, M2)[(i // 2) % 2])
        if i % 2 == 0: gtr(b, "D---------------", "D-------D-------")
        else: gtr(b, "D-------........", "D-----d-........")
        chords(SAW, b, "x---------------", 62) if i >= 4 else None
        bass(b, "half", i); drum(b, "half", i, fill=fills_for(i, L), crash_=i == 0)
        if last: FX.bar(b, "C5:4")
    elif n.startswith("サビ") or n == "最後のサビ":       # 改札をすり抜けて走る
        t = 1 if n == "最後のサビ" else 0; j = i % 8
        if j % 2 == 0: ph(WH, b, H[j // 2], t=t)
        if (n in ("サビ1", "サビ2") and i >= 16) or (n == "最後のサビ" and i >= 8):
            if j % 2 == 0: ph(LG, b, H[j // 2], t=t - 12)
        gtr(b, ("D-d-D-d-D-d-D-d-", "D-d-d-D-d-d-D-d-")[i % 2], ("D-d-d-D-d-d-D-d-", "D-d-D-d-D-d-D-d-")[i % 2])
        chords(SAW, b, ("x-------x-------", "x-----x-----x---")[i % 2], 66)
        bells(b, "x.x.x.x.x.x.x.x." if i % 2 == 0 else "x.x.x.x.x.......", up=i % 2 == 0)
        bass(b, "drive" if i % 4 < 2 else "push", i)
        kind = "beat" if (n == "サビ1" or (n == "サビ2" and i < 8)) else "ride" if i < L - 8 or n == "サビ2" else "beat"
        drum(b, kind, i, fill=fills_for(i, L), crash_=i % 4 == 0)
    elif n == "間奏":                                   # 口笛とギターのおいかけっこ（4小節ごと: 口笛2小節→ギター2小節）
        j = i % 8; rnd_ = (i // 8)
        if j == 0: ph(WH, b, L1)
        elif j == 4: ph(WH, b, L2)
        if j in (2, 3, 6, 7): LG.bar(b, ANS[(j - 2 if j < 4 else j - 4) + (4 if rnd_ == 1 else 0)])
        if rnd_ == 2 and j % 2 == 0: ph(LG, b, H[j // 2], t=-12)                                          # 3回目は、ギターがフックを低く
        gtr(b, "D-d-D-d-D-d-D-d-", "D-d-d-D-d-d-D-d-") if rnd_ > 0 or j >= 4 else gtr(b, "D-------D-------", "D---------------")
        if j in (3, 7): CHOP.bar(b, " ".join(f"{N(v)}:0.125" for v in [sorted(voice(ch, 72, 3))[q % 3] for q in range(16)]) + " R:2")   # グリッチ（音のこま切れ）
        bass(b, "push" if rnd_ > 0 else "drive", i); drum(b, "two" if rnd_ != 1 else "beat", i, fill=fills_for(i, L), crash_=i % 8 == 0)
        if rnd_ > 0: chords(SAW, b, "x-------x-------", 64)
    elif n == "静けさ":                                 # ホームでひと息: ピアノと口笛（フックを半分の速さで）
        if i % 4 == 0: ph(WH, b, H[i // 4], k=4)
        chords(PIA, b, ("x-------x-------", "x---x---x-------")[i % 2], 62)
        bass(b, "whole", i) if i >= 8 else None
        if i >= 8: drum(b, "rim", i, fill="lin4" if last else None)
        if i >= 12: garp(b, ("0-1-2-3-2-1-2-3-", "0-2-1-3-2-4-3-1-")[i % 2])
    elif n == "落ち":                                   # ひと息のあと、ベースが口笛の節を低くなぞって、口笛が答える
        if i % 4 == 0: ph(BASS, b, M1 if i == 0 else O1, t=-36 if i == 0 else -36)
        if i % 4 == 2: ph(WH, b, (M2, O2)[i // 4])
        gtr(b, "D---------------", "D-------D-------"); chords(SAW, b, "x---------------", 60)            # 鳴りを切らさない（場面の中で急に小さくしない）
        drum(b, "half", i, fill="toms" if last else None, crash_=i == 4)
    elif n == "溜め":                                   # 電車が来る: スネアがだんだん細かく
        gtr(b, "D---------------" if i < 2 else "D-d-D-d-D-d-D-d-", left=i >= 1)
        BASS.bar(b, f"{N(broot(ch))}:4" if i < 2 else " ".join(f"{N(broot(ch))}:0.5" for _ in range(8)))
        D.set(b, "X...............", ("....X.......X...", "..X...X...X...X.", "x.x.x.x.x.x.x.x.", "xxxxxxxxxxxXXXXX")[i], NO)
        if i == 2: FX.bar(b, "R:0.5 C5:3.5") if False else None
        if i == 3: FX.bar(b, "C5:4"); chords(SAW, b, "x---------------", 64)
    elif n == "終わり":                                 # ドアが閉まり、口笛だけが残る
        if i < 8:
            if i % 2 == 0: ph(WH, b, H[i // 2], t=1)
            if i < 4: gtr(b, ("D-d-D-d-D-d-D-d-", "D-------D-------")[i % 2], left=i < 2); bass(b, "drive" if i < 2 else "half", i); drum(b, "beat" if i < 2 else "half", i, crash_=i == 0)
            elif i < 6: gtr(b, "D---------------", left=False); bass(b, "whole", i)
            else: garp(b, "0-1-2-3-2-1-2-3-") if i == 6 else None
        elif i == 8: ph(WH, b, H[0], t=1, cut=4.5)
        if i == 9: SR.end(b)
SL.end(S.nb); SR.end(S.nb)

S.fade_out = 0
S.desc = ("仮: インスト。アニメ調のキュートコアロック・200・イ短調寄り（最後のサビは半音上）。人間の録音（口笛のような澄んだ音・1分26秒）を音に起こした節が主題。"
          "半音でひっかかる飾りの音もそのまま。誰もいない朝の駅で口笛を吹きはじめ、改札をすり抜けて走り、最後はドアが閉まって口笛だけが残る。"
          "フックの最後のラに、場面ごとにちがう和音の色。ギターは左右の和音と単音のクリーン（コーラスなし）。自作")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)

from vt3x_lib import load, save
path = sys.argv[1]
js = load(path); print("  ギターの強さ:", SL.velocity(js) + SR.velocity(js)); save(path, js)
js = load(path); drum_center(js); js["human"] = 0.4; js["guitarWobble"] = False; js["swing16"] = 0.0; js["grooveFeel"] = "tight"
js.setdefault("drumMix", {}).setdefault("kick", {})["level"] = 0.85
js["rit"] = {"bar": S.nb - 3, "bars": 3, "to": 0.7}
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^R:0(\.0*)?$", x))   # 丸めで長さ0になった休み
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
