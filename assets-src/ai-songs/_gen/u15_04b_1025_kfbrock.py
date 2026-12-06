# U15-04b「1025（仮）アルペジオ Kawaii future bass ロック版」— 2026-12-06 人間「1025のアルペジオKawaii_future_bassロックも作ってみて」
# 元: u15_04_1025.py（トラップ寄りのポップ・7.76）。旋律・和音・形は同じ。ジャンルを「Kawaii future bass × ロック」に変え、アルペジオを主役の伴奏にした。
# アルペジオ（この版の顔）: 元のクリーンギター（39番・crystal・コーラスなし）の分散和音を残し、その上に矩形波のプラックの16分のアルペジオ、
#   グロッケンの8分のアルペジオを重ねる（場面ごとに1つずつ増える）。サビの切れ目は「ピロピロピロピーン」（人間のお気に入り）。
# ロック: 左右の歪みギター（loudrock・TRiDENT の参考の音 glossy-jrock）・指弾きのベース・ドラムは crocell-punch（TRiDENT のドラム）。
# KFB: サビのしゃくって開くスーパーソウ・ドロップは半分の速さで声のチョップがサビの旋律を歌う・サブベース・ドロップの1拍前は全員休み。
# 物語は元と同じ: 10月の昼下がり、窓ぎわで遠くへ行った人の手紙を読み返す → ロック版では、読み終えて手紙を持ったまま走り出す。
from cc3_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
VOCAL = False

S = Song("99", "u15-1025r", "1025（仮）アルペジオ KFB ロック版", "1025 (arpeggio KFB rock)", 142, 4, "C", "major", "Kawaii future bass × ロック（アルペジオが主役の伴奏・インスト）")
S.kit = "crocell-punch"; S.flags = "--bass finger " + (("--ref-tone " + _os.environ["REFTONE"] + " ") if _os.environ.get("REFTONE") else "") + S.flags   # v4: 参考の音 glossy-jrock を外して比べる（高い所が +12.5dB 出すぎるため） + " --space room --space-wet 0.1"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.35

VA = ["Fadd9", "Gsus4", "Am7", "Em7", "Fadd9", "Gsus4", "Cmaj7", "C"]
PRE = ["Dm7", "Em7", "Fmaj7", "G", "Dm7", "Em7", "Fmaj7", "G7"]
CHO = ["Fadd9", "G", "Am7", "Em7", "Fadd9", "G", "Cmaj7", "C", "Fadd9", "G", "Am7", "Em7", "Fadd9", "G", "Am7", "G"]
CHO3 = CHO[:15] + ["C"]
CH = {"前奏": VA, "A1": VA * 2, "B1": PRE, "サビ1": CHO, "間奏": VA, "A2": VA * 2, "B2": PRE, "サビ2": CHO, "ドロップ": VA + VA[:4],
      "落ち": VA, "サビ3": CHO3, "終わり": VA + ["Fadd9", "Gsus4", "Cmaj7", "Cmaj7"]}
KIND = {"前奏": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間奏": "solo", "A2": "verse", "B2": "pre", "サビ2": "chorus",
        "ドロップ": "drop", "落ち": "bridge", "サビ3": "chorus", "終わり": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
SCL = {0, 2, 4, 5, 7, 9, 11}

# ================= 旋律 =================
M_V = ["A4:0.5 C5:0.5 G5:1 F5:0.5 E5:0.5 C5:1",
       "D5:1.5 C5:0.5 D5:0.5 G4:1.5",
       "R:0.5 E5:0.5 D5:0.5 E5:0.5 G5:1 E5:1",
       "D5:2 B4:1 R:1",
       "A4:0.5 C5:0.5 A5:1 G5:0.5 F5:0.5 E5:1",
       "D5:0.75 E5:0.25 D5:0.5 C5:0.5 G4:2",
       "R:0.5 E5:0.5 G5:0.5 B5:0.5 C6:1 G5:1",                      # 元5: C6 → G5
       "E5:3 R:1"]
M_V2 = M_V[:3] + ["D5:0.5 E5:0.5 D5:0.5 B4:0.5 G4:2"] + M_V[4:6] + ["R:0.5 E5:0.5 G5:0.5 C6:0.5 B5:1 G5:1", "E5:1 D5:1 C5:2"]
M_P = ["F5:0.75 E5:0.25 F5:0.5 A5:0.5 F5:1 D5:1",                     # 元42: E-F-F-E のゆれ
       "E5:0.75 D5:0.25 E5:0.5 G5:0.5 E5:1 B4:1",
       "C5:0.5 E5:0.5 F5:0.5 A5:0.5 C6:1 A5:1",
       "B5:2 G5:1 D5:1",
       "F5:0.75 E5:0.25 F5:0.5 A5:0.5 F5:1 D5:1",
       "G5:0.75 E5:0.25 G5:0.5 B5:0.5 G5:1 E5:1",
       "A5:0.5 C6:0.5 A5:0.5 F5:0.5 E5:1 C5:1",
       "D5:0.5 F5:0.5 G5:0.5 B5:0.5 D6:2"]
M_C = ["C6:1 A5:0.5 G5:0.5 A5:1 C6:1",
       "B5:0.5 A5:0.5 G5:0.5 D5:0.5 G5:2",
       "A5:0.5 B5:0.5 C6:1 D6:0.5 C6:0.5 G5:1",                      # 元59: A-B-C-D と駆け上がる
       "E5:0.5 G5:0.5 B5:1 G5:2",
       "C6:1 A5:0.5 G5:0.5 A5:1 C6:1",
       "D6:0.5 C6:0.5 B5:0.5 G5:0.5 D5:2",
       "E5:0.5 G5:0.5 C6:0.25 B5:0.75 C6:0.5 B5:0.5 G5:1",          # 元60
       "C6:3 R:1"]
M_C2 = M_C[:6] + ["A5:0.5 G5:0.5 E5:0.5 C5:0.5 E5:1 G5:1", "G5:2 D5:2"]
MEL = {"前奏": ["R:4"] * 8, "A1": M_V + M_V2, "B1": M_P, "サビ1": M_C + M_C2, "間奏": ["R:4"] * 8, "A2": M_V2 + M_V, "B2": M_P, "サビ2": M_C + M_C2,
       "ドロップ": ["R:4"] * 12, "落ち": ["R:4"] * 8, "サビ3": M_C + M_C2[:7] + ["C6:4!"], "終わり": M_V[:2] + ["R:4"] * 10}

def phrase(s, mode, i=0):
    out = []; pos = 0.0; first = True
    for x in s.split():
        m = _re.match(r"^([A-G][#b]?\d|R):([0-9.]+)([!,_]?)$", x)
        if not m: out.append(x); continue
        n, L, mk = m[1], float(m[2]), m[3]
        if n == "R": out.append(x); pos += L; continue
        on = abs(pos - round(pos)) < 1e-6
        if mode == "verse" and not on and L in (0.5, 0.75): out += [f"{n}:{L - 0.25:g},", "R:0.25"]; pos += L; first = False; continue
        if mode == "pre": mk = mk or ("!" if (on and i >= 4) else ("," if (not on and i < 4) else ""))
        elif mode == "chorus" and (first or L >= 1.5): mk = "!"
        elif mode == "soft" and not on: mk = mk or ","
        out.append(f"{n}:{L:g}{mk}"); pos += L; first = False
    return " ".join(out)
MODE = {"verse": "verse", "pre": "pre", "chorus": "chorus", "intro": "soft", "solo": "soft", "drop": "chorus", "bridge": "soft", "outro": "soft"}


LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
HP = lambda f: {"type": "filter", "kind": "highpass", "freq": f, "q": 0.7}
DL = lambda beats, mix, fb: {"type": "pingpong", "beats": beats, "mix": mix, "feedback": fb}
LEAD = S.track("主役（声のようなリード）", "lead", patch="kfbFormantLead", volume=0.07, pan=0.0, reverb=0.22, fx=[LP(4800), DL(0.75, 0.14, 0.24)])
NSP = lambda v, pn: {"volume": v, "pan": pn, "amp": "crystal", "chorus": 0, "reverb": 0.25, "humanPitch": 0, "sustain": 1.8, "release": 0.5, "fx": [HP(110)]}
GN = [S.track(f"クリーンギター（39番・分散和音）{i + 1}弦め", "guitar", **NSP(0.08, -0.3)) for i in range(6)]
SN = G2.Strummer(GN, S, 1025)
GSP = lambda v, pn: {**{k: v_ for k, v_ in rock_gtr_spec(v, pn).items() if k not in ("guitarTone", "fx")}, "amp": "loudrock", "chorus": 0, "sustain": 3.0, "release": 0.9, "fx": [HP(150)]}
GL = [S.track(f"Lギター{i + 1}弦め", "distGuitar", **GSP(0.085, -0.62)) for i in range(6)]
GR = [S.track(f"Rギター{i + 1}弦め", "distGuitar", **GSP(0.08, 0.62)) for i in range(6)]
SL, SR = G2.Strummer(GL, S, 10251), G2.Strummer(GR, S, 10252)
for _st in (SL, SR): _st.gap = 0.0
BASS = S.track("指弾きのベース", "bass", **{**rock_bass_spec(0.2), "amp": "bassSplit", "ampDrive": 0.3})
SUB = S.track("サブベース（ドロップ）", "bass", patch="kfbSub", volume=0.06, pan=0, duck=0.3)
PLK = S.track("矩形波のプラック（16分のアルペジオ）", "lead", patch="kfbSquarePluck", volume=0.03, pan=0.32, reverb=0.2, fx=[LP(4200), DL(0.75, 0.26, 0.34)])
GLK = S.track("グロッケン（8分のアルペジオ）", "lead", patch="kfbGlocken", volume=0.026, pan=-0.32, reverb=0.3, fx=[LP(4500), DL(0.5, 0.16, 0.22)])
SAW = [S.track(f"しゃくって開くスーパーソウ{i + 1}", "pad", patch="kfbSupersawWide", volume=0.02, pan=(-0.5, 0.5, 0.0, -0.25)[i], reverb=0.2, duck=DUCK, fx=rack_supersaw(200, 4400)) for i in range(4)]
CHOP = S.track("声のチョップ（ドロップの旋律）", "lead", patch="kfbChopAh", volume=0.045, pan=0.1, reverb=0.25, fx=[LP(5400), DL(0.5, 0.14, 0.22)])
RIS = S.track("効果音（上がっていく音）", "pad", patch="fxRiser", volume=0.024, pan=0, reverb=0.3)
# v5（人間「1025にシンセの追加、盛り上がるようなFX追加しましょう」）: シンセ2種と、盛り上げる FX 5種を足した
BRS = [S.track(f"シンセのブラス（裏の短い打ち）{i + 1}", "lead", patch="kfbSynthBrass", volume=0.028, pan=(-0.35, 0.35, 0.0)[i], reverb=0.15, fx=[HP(200), LP(4800)]) for i in range(3)]
CTR = S.track("対旋律のシンセ（幻想的なベル）", "lead", patch="kfbOdinEtherealBells", volume=0.026, pan=-0.2, reverb=0.4, fx=[LP(5200), DL(0.75, 0.2, 0.3)])
REV = S.track("FX: 逆回しのふくらみ（サビへ吸いこむ）", "guitar", patch="kfbReverseSwell", volume=0.035, pan=0, reverb=0.3, modulate=False)
CYR = S.track("FX: シンバルの逆回し", "pad", patch="cymbalFx", volume=0.05, pan=0.0)
DIVE = S.track("FX: 下がっていく音（サビのあと）", "pad", patch="kfbFilterDive", volume=0.03, pan=0.0, reverb=0.35)
SPK = S.track("FX: きらきら", "lead", patch="kawaiiFx", volume=0.022, pan=0.2, reverb=0.3, modulate=False)
# v6（人間「前奏のシンセのピロピロ感合わないかなー。あれとは別の感じで入れて」）: 前奏は16分のアルペジオをやめ、
#   付点8分でゆっくり跳ねるデジタルのマレット（やまびこつき）と、だんだん開いてふくらむスーパーソウにした
DMA = S.track("前奏のシンセ（付点8分のデジタルマレット）", "lead", patch="kfbDigiMallet", volume=0.035, pan=0.25, reverb=0.3, fx=[LP(4600), DL(0.75, 0.3, 0.38)])
SWL = [S.track(f"前奏のふくらむスーパーソウ{i + 1}", "pad", patch="kfbSupersawSwell", volume=0.018, pan=(-0.45, 0.45, 0.0)[i], reverb=0.35, fx=[HP(220), LP(4200)]) for i in range(3)]
# v7（人間「シンセ空間系で」）: 前奏のシンセを空間系に。マレットをやめ、大きな響きのきらめくパッドと、長いやまびこで遠くへ消えていく幻想的なベルの単音
SHM = [S.track(f"前奏の空間のパッド（きらめき）{i + 1}", "pad", patch="kfbShimmerPad", volume=0.02, pan=(-0.6, 0.6, 0.0)[i], reverb=0.65, fx=[HP(250), LP(5000)]) for i in range(3)]
AIR = S.track("前奏の空間のベル（遠くへ消える）", "lead", patch="kfbOdinEtherealBells", volume=0.03, pan=0.3, reverb=0.6, fx=[LP(4800), DL(1.5, 0.4, 0.55)])
IMP = S.track("インパクト", "impactHit", volume=0.045, pan=0.0, reverb=0.4)

def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def narp(b, pat):
    c = simple(S.chords[b]); SN.arp(b, pat, G2.open_shape(c) or G2.low_shape(c, with_third=True))
ARP = ("0-2-1-3-2-4-3-1-", "0-1-2-3-4-3-2-1-", "0---2-1-3---2-4-", "0-2-3-1-4-2-3-5-")
TRI = [None]
def gtr(b, pl, pr):
    c = simple(S.chords[b]); lo = G2.low_shape(c, with_third=True); TRI[0] = G2.triad(c, TRI[0], top_lo=64, top_hi=72, groups=((2, 3, 4), (3, 4, 5)))
    SL.bar(b, pl, lo); SR.bar(b, pr, TRI[0])
G8 = ("D-u-D-u-D-U-d-u-", "D-u-d-U-D-u-d-U-", "D---D-U---U-D-u-", "D-u-D-U---U-D-U-")
G8R = ("D-U-d-u-D-U-d-u-", "D---d-U-D-u-d-U-", "D-u-D-u-d-U-D-U-", "D-U---U-D-U-d-u-")
HIT = ("D---------------", "D-------D-------")
def plk(b, c=72):
    v = sorted(voice(S.chords[b], c, 4)); seq = (v + [v[-1] + 12] + v[::-1][:-1]) * 4; PLK.bar(b, " ".join(f"{N(seq[k])}:0.25" for k in range(16)))
def piro(b, start=12, n=4, lo=84):
    cp = {x % 12 for x in voice(S.chords[b], 60, 4)}; ts = [m for m in range(lo, lo + 24) if m % 12 in cp][:n]
    PLK.bar(b, " ".join([f"R:{start / 4:g}"] + [f"{N(m)}:{0.25 if k < len(ts) - 1 else (16 - start) / 4 - 0.25 * (len(ts) - 1):g}" for k, m in enumerate(ts)]))
def glk(b, c=84):
    v = sorted(voice(S.chords[b], c, 3)); seq = [v[0], v[1], v[2], v[1]] * 2; GLK.bar(b, " ".join(f"{N(x)}:0.5" for x in seq))
def bass(b, kind):
    r = low_root(S.chords[b], 28)
    if kind == "8": BASS.bar(b, " ".join(f"{N(r)}:0.5" for _ in range(8)))
    elif kind == "a": BASS.bar(b, f"{N(r)}:1.5 {N(r)}:0.5 R:0.5 {N(r)}:0.5 {N(r + 7)}:0.5 {N(r + 12)}:0.5'")
    elif kind == "hold": BASS.bar(b, f"{N(r)}:4")
DRS = {"rock": [dict(k="X.....x.X.x.....", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.....x.X.....x.", s="....X..o....X...", h="x.x.x.x.x.x.x.xO")],
       "ride": [dict(k="X.....x.X.x.....", s="....X..o....X...", h=NO, c="r.r.u.r.r.r.u.r."), dict(k="X.....x...x.X...", s="....X.......X.o.", h=NO, c="r.r.u.r.r.r.u.r.")],
       "light": [dict(k="X.......X.......", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="X.....x.........", s="........X.......", h="x.x.x.x.x.x.x.x.")],
       "half": [dict(k="X.........x.....", s="........X.......", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...x.....", s="........X.....o.", h="x.x.x.x.x.x.x.x.")],
       "push": [dict(k="X...X...X...X...", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X...X...X.X.X...", s="....X..o....X...", h="x.x.x.x.x.x.x.xO")]}
TR = _rnd.Random(10253)
LIN8 = ["SK1KSK4K", "1K2K4KSN", "SS1K22K4", "SKS1K2K4"]; LIN4 = ["SK1K", "1K4K", "SS4K", "K2K4"]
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
    g = DRS[kind][i % len(DRS[kind])]; bar = {"k": g["k"], "s": g["s"], "h": g["h"], "t": g.get("t", NO), "c": g.get("c", NO)}
    if fill == "lin4": put_lin(bar, TR.choice(LIN4))
    elif fill == "lin8": put_lin(bar, TR.choice(LIN8))
    elif fill == "gmd":
        f = None and LIB.gmd_fill_bar(bpm=130, energy=(0.6, 1.0))
        if f: bar.update({k: f[k] for k in "kshtc"})
        else: put_lin(bar, TR.choice(LIN8))
    elif fill == "stop": bar = {k: bar[k][:8] + "." * 8 for k in "kshtc"}
    if crash_: bar["c"] = "C" + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)

for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    LEAD.bar(b, phrase(MEL[n][i], MODE[kd], i))
    if n == "前奏":                                       # クリーンギターの分散和音だけ → 3小節めから矩形波のアルペジオ → 7小節めからドラムとベース
        narp(b, ARP[i % 4])
        held(SHM, b, 67, "?:4")                                                                         # 大きく響くきらめくパッドが空間を作る
        if i % 2 == 0: v_ = sorted(voice(S.chords[b], 79, 3)); AIR.bar(b, f"{N(v_[-1])}:1.5 R:1 {N(v_[1])}:1.5")   # 長いやまびこのベルが2小節に1回、遠くへ消える
        if i >= 4: held(SWL, b, 64, "?:4")
        if i >= 6: bass(b, "8"); drum(b, "light", fill="lin8" if last else None, i=i)
    elif kd == "verse":                                  # A: 分散和音・指弾きのベース・軽いロックのドラム（A2 はライド）。9小節めから矩形波のアルペジオ
        narp(b, ARP[i % 4]); bass(b, "a"); drum(b, "ride" if n == "A2" else "light", fill="lin4" if i % 8 == 7 else None, i=i)
        if i >= 8: plk(b)
        if last: RIS.bar(b, "D4:4")
    elif kd == "pre":                                    # B: 左右の歪みギターが入る。グロッケンのアルペジオも加わる
        gtr(b, G8[i % 4], G8R[i % 4]); bass(b, "8"); glk(b); plk(b)
        drum(b, "push", fill="lin8" if last else None, crash_=i == 0, i=i)
        if i >= 4: held(BRS, b, 67, "R:0.5 ?:0.25 R:0.75 ?:0.25 R:0.75 ?:0.25 R:0.75 ?:0.25 R:0.25")     # 後半からブラスが裏で押す
        if i == L - 2: RIS.bar(b, "D4:8")
        if last: REV.bar(b, "R:2 C4:2"); CYR.bar(b, "R:1 C4:3")
    elif kd == "chorus":                                 # サビ: 全部のアルペジオ＋歪みギター＋しゃくって開くスーパーソウ。4小節ごとにピロピロピロピーン
        gtr(b, G8[i % 4], G8R[i % 4]); bass(b, "8"); scoop_chords(S, SAW, b, ("X-------x-----x-", "X-----x-X-------")[i % 2], 60)
        narp(b, ARP[i % 4]); glk(b)
        if i % 4 == 3: piro(b)
        else: plk(b)
        drum(b, "rock", fill=("lin8" if i % 8 == 7 else None), crash_=i % 8 == 0, i=i)
        if i % 8 == 0: IMP.bar(b, "C2:4")                                                   # サビの頭ごとにインパクト
        if i % 2 == 1: held(BRS, b, 67, "R:0.5 ?:0.25 R:1.25 ?:0.25 R:0.25 ?:0.5 R:1")      # ブラスの短い打ち（2小節に1回）
        if n != "サビ1": CTR.bar(b, " ".join(f"{N(x)}:2" for x in sorted(voice(S.chords[b], 79, 3))[-1:] * 2))   # サビ2・3は高い対旋律がのびる
        if i % 8 == 3: SPK.bar(b, "R:3 D4:1")
        if i % 8 == 7: REV.bar(b, "R:2 C4:2")
    elif kd == "solo":                                   # 間奏: クリーンギターの分散和音とグロッケンのアルペジオが前に
        if i == 0: DIVE.bar(b, "C4:4")
        narp(b, ARP[(i + 2) % 4]); glk(b, 79); bass(b, "a"); drum(b, "ride", fill="lin4" if last else None, i=i)
    elif kd == "drop":                                   # ドロップ: 半分の速さ。声のチョップがサビの旋律を歌い、スーパーソウを刻み、歪みギターは頭だけ
        CHOP.bar(b, (M_C + M_C2)[i]); scoop_chords(S, SAW, b, ("x.xx.x.xx.x.xx.x", "x.xx.x.xx.xx.x.x")[i % 2], 60, scoop=False)
        gtr(b, HIT[i % 2], HIT[i % 2]); SUB.bar(b, f"{N(low_root(S.chords[b], 24))}:4"); plk(b, 76)
        drum(b, "half", crash_=i == 0, i=i)
        if i == 0: IMP.bar(b, "C2:4"); DIVE.bar(b, "C4:4")
        if i >= 6: held(BRS, b, 67, "?:0.5! R:1.5 ?:0.25 R:0.25 ?:0.25 R:1.25")
        if i == L - 1: RIS.bar(b, "R:2 D4:2")
    elif kd == "bridge":                                 # 落ち: クリーンギターとグロッケンのアルペジオ（後半は矩形波も）。最後の1拍は全員休み
        narp(b, ARP[i % 4]); glk(b, 79)
        if i >= 4: plk(b)
        if i == 0: DIVE.bar(b, "C4:4")
        if i == L - 2: RIS.bar(b, "D4:8")
        if last: REV.bar(b, "R:2 C4:2"); CYR.bar(b, "R:1 C4:3")
        if last: RIS.bar(b, "D4:4")
    elif kd == "outro":                                  # 終わり: アルペジオが1つずつ抜けて、クリーンギターの分散和音だけが残る
        narp(b, ARP[i % 4])
        if i < 8: plk(b)
        if i < 4: glk(b); bass(b, "a"); drum(b, "light", i=i)
for _st in (SN, SL, SR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.fade_out = 8.0
S.desc = ("仮: 1025 を Kawaii future bass × ロックにした版（インスト）。142・ハ長調。旋律・和音・形は元の版と同じ。アルペジオが主役の伴奏: "
          "元のクリーンギター（39番）の分散和音に、矩形波のプラックの16分とグロッケンの8分のアルペジオを場面ごとに重ねる。左右の歪みギター・指弾きのベース・"
          "TRiDENT のドラム。サビはしゃくって開くスーパーソウ、ドロップは半分の速さで声のチョップがサビの旋律を歌う。")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, final_gain, scene_gain
path = _sys.argv[1]
js = load(path)
for st in (SN, SL, SR): st.velocity(js)
save(path, js)
final_gain(path, {"前奏": 3.0, "A1": 1.6, "B1": 1.3, "サビ1": 1.4, "間奏": 2.5, "A2": 1.4, "B2": 1.35, "サビ2": 1.5, "ドロップ": 1.6, "落ち": 3.0, "サビ3": 1.6, "終わり": 2.5})   # 値は dB（場面の変わり目で全体を大きく下げると、鳴りつづけるギターが急に小さくなるので控えめ）
scene_gain(path, S, {"A1": 0.9, "B1": 1.0, "サビ1": 1.15, "A2": 0.95, "B2": 1.05, "サビ2": 1.2, "サビ3": 1.3, "終わり": 0.85}, only=lambda p: "主役" in p["role"])
# v4: 前奏の最初の4秒が本体より -14.8dB → 前奏のアルペジオ（クリーンギター・矩形波・グロッケン）を、頭を大きく（2倍）して8小節かけてなめらかに元へ戻す
js = load(path); _r = [2.0, 1.9, 1.75, 1.6, 1.45, 1.3, 1.15, 1.0]
for p_ in js["parts"]:
    if any(w in p_["role"] for w in ("クリーンギター", "プラック", "グロッケン", "前奏の空間", "前奏のふくらむ")):
        g = (list(p_.get("barGain", [1] * S.nb)) + [1] * S.nb)[:S.nb]
        for k_ in range(8): g[k_] = round(min(2.0, g[k_] * _r[k_]), 4)
        p_["barGain"] = g
save(path, js)
js = load(path); js["human"] = 0.3; js["guitarWobble"] = False; js["swing16"] = 0.0; js["grooveFeel"] = "tight"
# ミックスダウン（dB）: v1（7.56）のサビ1を測った: 主役が伴奏の中域より -11.5dB で歪みギターに埋もれる・和音の低中域がベースより +14.5dB・高い所が +8.7dB 出すぎ
#   → 主役 +5、左右の歪みギター -4 さらに（-8）。測り直すと主役の中域がまだ -4dB・低中域 +12.5 → 主役 +8・ギター -10・ギターは 150Hz より下を切る、アルペジオのシンセ -2、スーパーソウ -2、ベース +1、ハイハットとシンバル -3。前奏（-15dB）と落ち（-29dB）は大きく
MIXDB = {"Lギター": -10, "Rギター": -10, "主役（": 8, "プラック": -2, "グロッケン": -2, "スーパーソウ": -2, "指弾き": 1, "ハイハット": -6, "シンバル": -6, "クリーンギター": 5}
# v5: 足したシンセと FX は測ってから決める
# v3: v2（7.84）でも前奏が本体より -19.6dB・落ち -34dB（クリーンギターだけだと小さい）・高い所が +13.5dB → クリーンギター +5、ハイハットとシンバルをさらに -3、アルペジオのシンセの上を丸める
MIXDB.update({k: float(v) for k, v in (x.split("=") for x in _os.environ.get("MIXDB", "").split(",") if "=" in x)})
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^R:0(\.0*)?$", x))
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
