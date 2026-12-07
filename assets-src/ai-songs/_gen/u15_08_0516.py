# U15-08「1130_0516（仮）」— 2026-12-07 人間「次作りましょう」「いや、ロック調にしましょう」「自転車は飽きたなー」（15曲の8曲め・インスト）
# 元: 打ち込み（耳コピ）11/30 5:16。120 BPM・ト短調（変ロ長調のあいだ）。和音は Ebmaj7 と Gm7 を行き来して、Cm7→E♭→B♭sus4 へ動く。
#   鍵盤の「B♭ を2回打って上の F へ」、低い E♭、ベースの E♭→D→G の下がり、8分のハイハット。
# v4: サビと間奏にアコギを重ねる・ベースは bassSplit（歪み 0.3）・ドラムは TRiDENT（crocell-punch・参考の音 glossy-jrock）・サビは8分のハイハット・
#   オクターブのギター -3dB・リード -2dB（サビだけを書き出してくらべた: 7.06 → 7.57）
# 決まり（15曲で学んだこと）: 元の和音と「B♭・B♭→F」の形を土台にする。ジャンルは人間の指示でロック。旋律・場面・音はこの曲のために書いた。
# ジャンルの見本（調べた）: 左右に刻むギター＋少し内側にオクターブのギターで真ん中を埋める／A は幅をせまく、サビで左右いっぱいに層を足す（層は後の場面にとっておく）
#   ／ギターを歪ませすぎずに激しさを出すなら、ベースを歪ませる。
# 物語: 朝5時16分、閉店したライブハウス。片づけの終わったステージに、ギタリストがひとり残る。客のいないフロアへ、最後に1曲だけ鳴らす。
#   アンプの「ブーン」→ 歪んだベースだけ → 時計のようなオクターブのギター（元の B♭ の打ち）→ A は片側だけ・ハーフタイム → B で上がる →
#   サビは左右いっぱい → 間奏ソロ → 2番 → 照明が1つずつ消えるように楽器が抜ける → 最後のサビは全員 → 1発の「ジャーン」をのばして電源を切る。
# この曲だけの音: 元の鍵盤の「B♭・B♭→F」を、オクターブのギター（左右）で時計の針のように打つ。
from cc3_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
VOCAL = False

S = Song("99", "u15-0516", "1130_0516（仮）", "05:16", 120, 4, "G", "minor", "ミドルテンポのオルタナ・ロック（インスト・人間の打ち込みの形から）")
S.kit = "crocell-punch"; S.flags = "--bass finger --ref-tone glossy-jrock " + S.flags + " --space room --space-wet 0.1"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.3
VA = ["Ebmaj7", "Gm7", "Ebmaj7", "Gm7", "Cm7", "Eb", "Bbsus4", "Gm7"]           # 元の和音の流れ
VB = ["Cm7", "Eb", "Bbsus4", "Bb", "Cm7", "Eb", "F", "F"]
VC = ["Ebmaj7", "F", "Gm7", "Bb", "Ebmaj7", "F", "Bbsus4|Bb", "Bb"]           # サビ: E♭→F→Gm で、元の夢のような響きから一段明るく
SCN = [("電源", "intro", ["Ebmaj7", "Ebmaj7", "Gm7", "Gm7"]), ("前奏", "intro", ["Ebmaj7", "Gm7"] * 4), ("A1", "verse", VA * 2), ("B1", "pre", VB),
       ("サビ1", "chorus", VC * 2), ("間奏ソロ", "solo", ["Ebmaj7", "Gm7"] * 4), ("A2", "verse", VA * 2), ("B2", "pre", VB), ("サビ2", "chorus", VC * 2),
       ("照明が消える", "break", ["Ebmaj7", "Gm7"] * 4), ("最後のサビ", "chorus", VC * 2), ("終わり", "outro", ["Bb", "Bb"])]
for n, k, chs in SCN: S.scene(n, len(chs), k, chs)
S.plain_scenes = tuple(n for n, _, _ in SCN)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
c0 = lambda b: S.chords[b].split("|")[0]
c1 = lambda b: S.chords[b].split("|")[-1]
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}

# ================= 楽器 =================
GSP = lambda v, pn: {**{k: v_ for k, v_ in rock_gtr_spec(v, pn).items() if k not in ("guitarTone", "fx")}, "amp": _os.environ.get("GAMP", "overdrive"), "chorus": 0, "sustain": 2.6, "release": 0.6, "fx": [HP(150)] + ([LP(float(_os.environ["GLP"]))] if _os.environ.get("GLP") else [])}
GL = [S.track(f"Lギター{i + 1}弦め", "distGuitar", **GSP(0.08, -0.85)) for i in range(6)]
GR = [S.track(f"Rギター{i + 1}弦め", "distGuitar", **GSP(0.076, 0.85)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 51601), G2.Strummer(GR, S, 51602)
for _st in (SL, SR): _st.gap = 0.0
OCT = [S.track(f"オクターブのギター（{w}）", "distGuitar", **{**GSP(0.07, pn), "amp": "crunch" if k == 0 else "overdrive", "sustain": 1.0, "release": 0.25,
                                                         "reverb": 0.22, "fx": [HP(200), DL(0.75, 0.12, 0.2)]})
       for k, (w, pn) in enumerate((("左・下", -0.6), ("右・上", 0.6)))]
AGS = lambda v, pn: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "humanPitch": 0, "sustain": 1.4, "bright": -0.4, "reverb": 0.16, "fx": [HP(90), LP(7000)]}
GA = [S.track(f"アコギ{i + 1}弦め", "guitar", **AGS(0.09, -0.3)) for i in range(6)]
SA = G2.Strummer(GA, S, 51604); SA.gap = 0.01
def acou(b, pat):
    a, z = simple(c0(b)), simple(c1(b))
    if "|" in S.chords[b]: pat = pat[:8] + "D" + pat[9:]
    SA.bar(b, pat, G2.open_shape(a) or shape_lo(a), (G2.open_shape(z) or shape_lo(z)) if z != a else None, feel=8)
RIF = S.track("リフのギター（単音）", "distGuitar", **{**GSP(0.065, 0.3), "sustain": 1.2, "release": 0.3, "reverb": 0.2})
LEAD = S.track("リードのギター", "distGuitar", **{**{k: v_ for k, v_ in rock_gtr_spec(0.078, -0.08).items() if k not in ("guitarTone", "fx")},
               "amp": "delicate", "chorus": 0, "sustain": 2.4, "release": 0.9, "reverb": 0.32, "fx": [HP(160), LP(5600), DL(0.75, 0.16, 0.25)]})
BASS = S.track("歪んだ指弾きのベース", "bass", **{**rock_bass_spec(0.2), "amp": _os.environ.get("BAMP", "bassSplit"), "ampDrive": float(_os.environ.get("BDRV", "0.3"))})
HUM = S.track("アンプのブーン", "sub808", volume=0.045, pan=0.0)
DIVE = S.track("FX: 電源を切る音", "pad", patch="kfbFilterDive", volume=0.03, pan=0.0, reverb=0.3)
RIS = S.track("FX: 上がっていく音", "pad", patch="fxRiser", volume=0.02, pan=0, reverb=0.3)

def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def shape_lo(c): return G2.low_shape(c, with_third=True)
TRI = [None]
def gtr(b, pl, pr, feel=8):
    if "|" in S.chords[b]: pl, pr = (pl[:8] + "D" + pl[9:]) if pl else pl, (pr[:8] + "D" + pr[9:]) if pr else pr
    a, z = simple(c0(b)), simple(c1(b))
    TRI[0] = G2.triad(a, TRI[0], top_lo=64, top_hi=72, groups=((2, 3, 4), (3, 4, 5))); t1 = TRI[0]
    t2 = G2.triad(z, t1, top_lo=64, top_hi=72, groups=((2, 3, 4), (3, 4, 5))) if z != a else None
    if pl: SL.bar(b, pl, shape_lo(a), shape_lo(z) if z != a else None, feel=feel)
    if pr: SR.bar(b, pr, t1, t2, feel=feel)
def octg(b, s_):                                                            # オクターブのギター: 左は書いた音、右は1オクターブ上
    OCT[0].bar(b, s_)
    OCT[1].bar(b, " ".join(_re.sub(r"^([A-G][#b]?)(\d)", lambda m: nm(midi(m[1] + m[2]) + 12), x) if not x.startswith("R") else x for x in s_.split()))
# 元の鍵盤の「B♭・B♭ → F」（時計の針）。和音に合わせて上の音だけ変える
CLK = {"Ebmaj7": ("A#3:0.25! A#3:0.25", "G4"), "Gm7": ("A#3:0.25! A#3:0.25", "F4"), "Cm7": ("A#3:0.25! A#3:0.25", "G4"), "Eb": ("A#3:0.25! A#3:0.25", "G4"),
       "Bbsus4": ("A#3:0.25! A#3:0.25", "F4"), "Bb": ("A#3:0.25! A#3:0.25", "F4"), "F": ("A3:0.25! A3:0.25", "F4")}
def clock(b, i):
    hit, up = CLK.get(c0(b), CLK["Gm7"])
    octg(b, ("R:0.75 " + hit + " R:1.75 " + up + ":0.5 R:0.5") if i % 2 == 0 else ("R:0.75 " + hit + " R:0.75 D4:0.5 " + up + ":0.5 " + ("A#4" if up == "F4" else "C5") + ":1"))
SCL = {7, 9, 10, 0, 2, 3, 5}                                               # ト短調
def bass(b, kind, i=0):
    a = low_root(c0(b), 28); z = low_root(c1(b), 28); sp = a != z
    nx = low_root(c0(min(b + 1, S.nb - 1)), 28); ap = nx - 1 if nx - 1 >= 28 else nx + 1
    if kind == "power":                                                     # 電源: 元の E♭→D→G の下がり（歪んだベースだけ）
        BASS.bar(b, ("D#2:1.5! D#2:0.5 R:0.5 D#3:0.5 D#2:0.5 D2:0.5", "D2:1.5! D2:0.5 R:0.5 D2:0.25 D2:0.25 C2:0.5 A#1:0.5",
                     "G1:1.5! G1:0.5 R:0.5 G2:0.5 G1:0.5 A#1:0.5", "C2:1 A#1:0.5 G1:0.5 R:0.5 G1:0.25 A1:0.25 A#1:0.5 D2:0.5")[i % 4])
    elif kind == "drive":                                                   # 8分で押す（オクターブのはね・次の和音へのつなぎを句ごとに変える）
        ph = i % 4
        if sp: BASS.bar(b, " ".join([f"{N(a)}:0.5"] * 4 + [f"{N(z)}:0.5"] * 3 + [f"{N(z + 12)}:0.5"])); return
        BASS.bar(b, (" ".join([f"{N(a)}:0.5"] * 7 + [f"{N(a + 12)}:0.5"]), " ".join([f"{N(a)}:0.5"] * 6 + [f"{N(a + 7)}:0.5", f"{N(ap)}:0.5"]),
                     f"{N(a)}:0.5 {N(a)}:0.5 {N(a + 12)}:0.5 {N(a)}:0.5 {N(a)}:0.5 {N(a)}:0.5 {N(a + 10)}:0.5 {N(a + 12)}:0.5",
                     f"{N(a)}:0.5 {N(a)}:0.5 {N(a)}:0.5 {N(a)}:0.5 {N(a + 7)}:0.5 {N(a + 5)}:0.5 {N(a + 3 if a + 3 != ap else a + 2)}:0.5 {N(ap)}:0.5")[ph])
    elif kind == "half":                                                    # ハーフタイム: のばして、裏で少しだけ動く
        BASS.bar(b, (f"{N(a)}:2.5! {N(a)}:0.5 R:0.5 {N(a + 7)}:0.5", f"{N(a)}:1.5! {N(a + 12)}:0.5 {N(a)}:1 R:0.5 {N(ap)}:0.5")[i % 2] if not sp else f"{N(a)}:2 {N(z)}:2")
    elif kind == "pre": BASS.bar(b, " ".join([f"{N(a)}:1"] * 4) if i < 4 else " ".join([f"{N(a)}:0.5"] * 7 + [f"{N(ap)}:0.5"]))
    elif kind == "hold": BASS.bar(b, f"{N(a)}:4")
DRS = {"half": [dict(k="X.........x.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...x.....", s="........X.....o.", h="x.x.x.x.x.x.x.xO")],
       "half2": [dict(k="X.........x.....", s="........X.......", h=NO, c="r...r...r...r..."), dict(k="X.....x...x.....", s="........X...o...", h=NO, c="r...r...r.r.r...")],
       "pre": [dict(k="X.......X.......", s="....X.......X...", h=NO, t="..4...4...4...4."), dict(k="X.......X...X...", s="....X.......X...", h=NO, t="..4...4.4.4...4.")],
       "pre2": [dict(k="X...X...X...X...", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X...X...X.X.X...", s="....X..o....X...", h="x.x.x.x.x.x.x.xO")],
       "cho": [dict(k="X.....x.X.......", s="....X.......X...", h=NO, c="r.r.r.r.r.r.r.r."), dict(k="X.....x.X.x.....", s="....X..o....X...", h=NO, c="r.r.r.r.r.r.r.r.")],
       "cho2": [dict(k="X.....x.X.......", s="....X.......X...", h="..O...O...O...O."), dict(k="X.....x.X.....x.", s="....X.......X..o", h="..O...O...O...O.")],
       "solo": [dict(k="X.......X.x.....", s="....X.......X...", h=NO, c="u...u...u...u..."), dict(k="X.....x.X.......", s="....X..o....X...", h=NO, c="u...u...u.u.u...")],
       "four": [dict(k="X.......X.......", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.......X.x.....", s="....X.......X...", h="x.x.x.x.x.x.x.x.")]}
TR = _rnd.Random(51605)
LIN8 = ["SK1KSK4K", "1K2K4KSN", "SS1K22K4", "SKS1K2K4", "S.S.1144", "1122SS44"]; LIN4 = ["SK1K", "1K4K", "SS4K", "K2K4", "S.4K", "11SS"]
def put_lin(bar, seq):
    st = 16 - len(seq); L = {k: list(bar[k]) for k in "kshtc"}
    for j, ch in enumerate(seq):
        p = st + j
        for k in "kshtc": L[k][p] = "."
        if ch == "S": L["s"][p] = "X" if j == 0 else "x"
        elif ch == "K": L["k"][p] = "x"
        elif ch == "N": L["c"][p] = "N"; L["k"][p] = "X"
        elif ch == ".": pass
        else: L["t"][p] = ch
    for k in "kshtc": bar[k] = "".join(L[k])
def drum(b, kind, fill=None, crash_=False, i=0, bar_=None):
    g = bar_ or DRS[kind][i % len(DRS[kind])]; bar = {"k": g["k"], "s": g["s"], "h": g.get("h", NO), "t": g.get("t", NO), "c": g.get("c", NO)}
    if fill == "lin4": put_lin(bar, TR.choice(LIN4))
    elif fill == "lin8": put_lin(bar, TR.choice(LIN8))
    if crash_: bar["c"] = "C" + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)
G8L = ("D-u-D-u-D-U-d-u-", "D-u-d-U-D-u-d-U-", "D---D-U---U-D-u-", "D-u-D-U---U-D-U-")
G8R = ("D-U-d-u-D-U-d-u-", "D---d-U-D-u-d-U-", "D-u-D-u-d-U-D-U-", "D-U---U-D-U-d-u-")
GRING = ("D-------D-------", "D-------D-U-----")

# ================= 旋律（リードのギター）。元の「B♭・B♭ → F」を核にする。A は低く同じ音にとどまり、跳ぶのは1か所だけ =================
MA = ["R:0.5 G4:0.5 G4:0.5 A#4:1 G4:0.5 F4:1", "D4:2 R:1 F4:0.5 G4:0.5", "R:0.5 G4:0.5 G4:0.5 A#4:1 C5:0.5 A#4:1", "G4:2.5 R:1.5",
      "R:0.5 C5:0.5 C5:0.5 D#5:1 D5:0.5 C5:1", "A#4:1.5 G4:0.5 A#4:2", "R:0.5 D#5:0.5 D5:0.5 C5:0.5 A#4:1 F4:1", "G4:3 R:1"]
MA2 = MA[:4] + ["R:0.5 C5:0.5 D#5:0.5 G5:1.5! F5:1", "D#5:1 D5:1 C5:1 A#4:1", "C5:1.5 A#4:0.5 G4:1 F4:1", "G4:2 R:2"]
MA3 = ["R:0.75 G4:0.25 A#4:0.5 C5:0.5 A#4:0.5 G4:0.5 F4:1", "D4:1.5 F4:0.5 G4:1 R:1", "R:0.75 G4:0.25 A#4:0.5 D5:1 C5:0.5 A#4:1", "G4:1 A4:0.5 A#4:0.5 G4:2",
       "R:0.5 C5:0.25 D5:0.25 D#5:1.5 D5:0.5 C5:1", "A#4:0.5 C5:0.5 A#4:0.5 G4:0.5 A#4:2", "R:1 D#5:0.5 D5:0.5 C5:1 A#4:0.5 C5:0.5", "D5:3 R:1",
       "R:0.75 A#4:0.25 C5:0.5 D5:0.5 D#5:1 D5:1", "A#4:2 G4:1 F4:1", "R:0.75 A#4:0.25 C5:0.5 D5:0.5 G5:1.5! F5:0.5", "D5:2 C5:1 A#4:1",
       "R:0.5 G5:0.5 F5:0.5 D#5:0.5 D5:1 C5:1", "A#4:1 C5:0.5 D5:0.5 D#5:2", "D#5:1 D5:0.5 C5:0.5 A#4:1 C5:1", "G4:3 R:1"]   # v2: 2番は食いの入り方を変える（1番と同じリズムをくり返さない）
MB = ["G4:1 C5:1 D#5:1 G5:1", "F5:2 D#5:1 D5:1", "D#5:1.5 D5:0.5 C5:2", "D5:4", "G4:0.5 C5:0.5 D#5:1 G5:1 F5:1", "D#5:2 G5:2", "A5:2! G5:1 F5:1", "F5:3 R:1"]
MC = ["A#4:0.5! A#4:0.5 R:0.5 F5:1.5! D#5:0.5 D5:0.5", "C5:1 A4:1 F4:2", "A#4:0.5! A#4:0.5 R:0.5 F5:1.5! G5:0.5 F5:0.5", "D5:2 R:1 C5:0.5 D5:0.5",
      "D#5:0.5! D#5:0.5 R:0.5 A#5:1.5! G5:0.5 F5:0.5", "F5:1 D#5:0.5 D5:0.5 C5:2", "D#5:1 D5:1 C5:1 D5:1", "A#4:3 R:1"]
MC2 = MC + MC[:6] + ["D#5:0.5 F5:0.5 G5:1! F5:1 D#5:1", "D5:3 R:1"]
MS = ["G4:0.25 A#4:0.25 D5:0.25 F5:0.25 G5:1! F5:0.5 D5:0.5 A#4:1", "D5:0.5 F5:0.5 G5:0.5 A#5:1.5! A5:0.5 G5:0.5", "G5:1 F5:0.5 D#5:0.5 D5:1 A#4:1", "C5:0.5 D5:0.5 F5:1 G5:2!",
      "A#4:0.25 D5:0.25 F5:0.25 G5:0.25 A#5:1! A5:0.5 G5:0.5 F5:1", "G5:0.5 F5:0.5 D5:0.5 F5:1.5 G5:1", "A#5:1! G5:1 F5:1 D5:1", "G5:3 R:1"]
RIFB = ["C4:0.5 D#4:0.5 G4:0.5 D#4:0.5 C4:1 R:1", "D#4:0.5 G4:0.5 A#4:0.5 G4:0.5 D#4:1 R:1", "D#4:0.5 F4:0.5 A#4:0.5 F4:0.5 D#4:1 R:1", "D4:0.5 F4:0.5 A#4:0.5 F4:0.5 D4:2",
        "C4:0.5 D#4:0.5 G4:0.5 D#4:0.5 C4:0.5 D#4:0.5 G4:1", "D#4:0.5 G4:0.5 A#4:0.5 G4:0.5 D#4:0.5 G4:0.5 A#4:1", "F4:0.5 A4:0.5 C5:0.5 A4:0.5 F4:0.5 A4:0.5 C5:1", "F4:1 A4:1 C5:1 F5:1"]

# ================= 場面ごと =================
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    if n == "電源":                                       # アンプの「ブーン」（1小節め）→ 歪んだベースだけ（元の E♭→D→G）。4小節めの終わりでドラムが入りを告げる
        if i == 0: HUM.bar(b, "G1:4")
        bass(b, "power", i)
        if last: drum(b, None, bar_=dict(k=NO, s="............x.xX", h=NO))
    elif n == "前奏":                                     # 時計のオクターブのギター（元の B♭ の打ち）＋ハーフタイムのドラム＋ベース。後半で左のかき鳴らし
        clock(b, i); bass(b, "half", i); drum(b, "half", i=i, crash_=i == 0, fill="lin4" if last else None)
        if i >= 4: gtr(b, GRING[i % 2], None)
    elif n in ("A1", "A2"):                                # A: 片側（左）だけの刻みで幅をせまく。ハーフタイム。リードは低く、同じ音にとどまる
        m = (MA + MA2)[i] if n == "A1" else MA3[i]
        LEAD.bar(b, m); bass(b, "half", i); gtr(b, G8L[i % 4] if (n == "A2" or i >= 8) else GRING[i % 2], None)
        drum(b, "half" if (n == "A1" and i < 8) else "half2", i=i, crash_=i == 0, fill="lin4" if i % 8 == 7 else None)
        if n == "A2" and i % 2 == 0: clock(b, i)
    elif n in ("B1", "B2"):                                # B: 単音のリフ＋リード。タムで上がり、最後は8分のキックで押す
        RIF.bar(b, RIFB[i]); LEAD.bar(b, MB[i]); bass(b, "pre", i); gtr(b, None, GRING[i % 2])
        drum(b, "pre" if i < 4 else "pre2", i=i, fill="lin8" if last else None)
        if i == 4: RIS.bar(b, "D4:16")
    elif n in ("サビ1", "サビ2", "最後のサビ"):             # サビ: 左右いっぱいの8分のかき鳴らし＋オクターブのギター＋ライド。最後のサビはハイハットを開いて一段強く
        m = MC2[i]; LEAD.bar(b, m); bass(b, "drive", i)
        if _os.environ.get("CHOG") == "sparse": gtr(b, ("D---D-U---U-D-u-", "D-u-D-U---U-D-U-")[i % 2], ("D-------D-U-----", "D---D-U---U-D-u-")[i % 2])
        else: gtr(b, G8L[i % 4], G8R[(i + 1) % 4])
        if n != "サビ1" or i >= 8: clock(b, i)
        acou(b, ("D-u-D-U-D-u-D-U-", "D---D-U---U-D-U-")[i % 2])        # v4: サビにアコギを重ねる（サビだけで比べて 7.51 → 7.57）
        drum(b, _os.environ.get("CHOD") or ("cho2" if n == "最後のサビ" else "four"), i=i, crash_=i % 8 == 0, fill="lin8" if last else ("lin4" if i % 4 == 3 else None))
    elif n == "間奏ソロ":                                  # 間奏ソロ: リードのギター。右だけのかき鳴らし、ベースは8分
        LEAD.bar(b, MS[i]); gtr(b, None, G8R[i % 4]); acou(b, ("D-------D-U-----", "D---D-U---U-D-u-")[i % 2]); bass(b, "drive", i); drum(b, "solo", i=i, crash_=i == 0, fill="lin4" if last else None)
    elif n == "照明が消える":                             # 照明が1つずつ消える: 2小節ごとに、ドラム → 右のギター → 左のギター → ベースが抜ける。最後はオクターブのギターだけ
        clock(b, i)
        if i < 6: bass(b, "half", i)
        if i < 4: gtr(b, GRING[i % 2], GRING[(i + 1) % 2] if i < 2 else None)
        if i < 2: drum(b, "four", i=i)
        if i == 7: drum(b, None, bar_=dict(k="X...X...X...X...", s="........x.x.xxXX", h=NO))
    elif n == "終わり":                                    # 1発の「ジャーン」をのばして、電源を切る
        if i == 0:
            gtr(b, "D---------------", "D---------------"); octg(b, "A#3:4"); LEAD.bar(b, "D5:4"); BASS.bar(b, "A#1:4"); drum(b, None, bar_=dict(k="X...............", s="X...............", h=NO, c="C..............."))
        else: DIVE.bar(b, "A#3:3 R:1")                        # のばした響きの終わりに、電源を切る音
for st in (SL, SR, SA): st.end(min(S.nb, (st.last or 0) + 1))
S.fade_out = 1.5
S.desc = ("仮: 人間の打ち込み（11/30 05:16）の和音（Ebmaj7・Gm7・Cm7→E♭→B♭sus4）と「B♭・B♭→F」の形を土台にした曲（インスト）。120・ト短調。ミドルテンポのオルタナ・ロック。"
          "朝5時16分、閉店したライブハウスで、ギタリストがひとり最後に1曲だけ鳴らす。アンプのブーンと歪んだベースだけで始まり、オクターブのギターが時計の針のように打つ。"
          "A は片側だけ・ハーフタイム、サビは左右いっぱい。照明が消えるように楽器が1つずつ抜け、最後のサビは全員、1発のジャーンをのばして電源を切る。")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
post(_sys.argv[1], S, False, "clear", gains={"電源": 2.2, "前奏": 1.4, "A1": 1.2, "B1": 1.3, "サビ1": 1.4, "間奏ソロ": 1.35, "A2": 1.15, "B2": 1.3, "サビ2": 1.4,
                                             "照明が消える": 1.7, "最後のサビ": 1.35, "終わり": 1.5}, swing=0.0, feel="tight", human=0.3)
from vt3x_lib import load, save
js = load(_sys.argv[1]); js["dynamics"] = False
if _os.environ.get("KS"): js["drumMix"]["kick"]["level"], js["drumMix"]["snare"]["level"] = map(float, _os.environ["KS"].split(","))
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
for st in (SL, SR, SA): st.velocity(js)
MIXDB = {"Lギター": -9, "Rギター": -9, "オクターブのギター": -8, "リフのギター": -6, "リードのギター": -4, "ハイハット": -6, "シンバル": -5}
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
# v2: 照明が消える所で -4.3dB の段ができた → 残るベースとオクターブのギターを、抜けるのに合わせて少しずつ大きく（音の種類が減っても大きさは急に落とさない）
_b0 = S.sc("照明が消える")[0]
for p_ in js["parts"]:
    if "オクターブのギター" in p_["role"] or "ベース" in p_["role"]:
        g = (list(p_.get("barGain", [1] * S.nb)) + [1] * S.nb)[:S.nb]
        for k_, r_ in enumerate([1.0, 1.05, 1.2, 1.3, 1.45, 1.55, 1.75, 1.85]): g[_b0 + k_] = round(g[_b0 + k_] * r_, 4)
        p_["barGain"] = g
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^R:0(\.0*)?$", x))
save(_sys.argv[1], js)
