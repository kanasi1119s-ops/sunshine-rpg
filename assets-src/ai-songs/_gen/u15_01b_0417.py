# U15-01「0417（仮）」作り直し — 2026-12-05 人間「0417このままじゃ聴ける曲じゃないからガラッと変えていいよ」
# 物語: 4月17日、桜が散ったあとの朝。花が葉にかわる「葉桜」の日に、もう一度歩き出す。
# 人間の打ち込み（4/17）からもらったのは、サビの「下りてから大きく跳ね上がる」形だけ。旋律・和音・形・ジャンルは一から。
# ジャンル: ポストロック寄りのギターポップ（インスト）。92・ニ長調 → サビ3で全音上がってホ長調。約4分47秒。
# 形: 芽（ベースが1人で動機→鈴が答える）→ A1 → B1 → サビ1 → 間（太鼓が止まる）→ A2（そのままサビへ押し上げる）→ サビ2
#     → 散る（ロ短調・クリーンのリードギター）→ 積む（タムで少しずつ）→ サビ3（ホ長調）→ 葉桜（鈴と動機だけ）
# ミックスダウン（2026-12-05 の決まり）: チャンネルが 15 をこえてステムが書き出せないので、mixdown.py --json でグループごとに測った（v5 のサビ3・A2）。
#   v9（仕上げの圧縮を外して測り直した）: 鈴が主役より約 6dB 大きく、主役の中域が伴奏に負けていた → 鈴を鉄琴に替え、主役 +6dB（効きは約 +3dB）、
#   v10: サビ3のリードギターが主役より中域で 6dB 大きくなったので戻して -4dB、鉄琴も鳴る所で主役より大きいので volume 0.012・-6dB。ベースはドラムより +1.8dB（本人の好みで少し大きめ）なのでそのまま。クリーン -2／壁 -3／ピアノ -2／広がり -4／逆回し -2
#   上げ下げは volume ではなく gainDb で入れる（volume は音の強さ＝ベロシティになり、シンセの多くはほとんど大きさが変わらない。v6 で確かめた）
from kp10_lib import *
import gtr2_lib as G2
import os as _os, sys as _sys, random as _rnd, re as _re
VOCAL = False

S = Song("99", "u15-0417b", "0417（仮）", "0417", 92, 4, "D", "major", "ポストロック寄りのギターポップ（インスト・人間の打ち込みの形から）")
S.kit = "crocell-punch"; S.flags = "--bass finger --ref-tone glossy-jrock " + S.flags + " --space room --space-wet 0.1"
S.keep_old_synth = True; S.no_depth = True; S.keepers = {}; S.open_hat_vol = 0.32

HOOK = ["Gmaj9", "A6", "F#m7", "Bm9", "Gmaj9", "A/C#", "D/F#", "Bbmaj7"]
TAIL = ["Gmaj9", "A6", "Bm9", "Bm9"]
VERSE = ["Dmaj7", "Dmaj7/C#", "Bm7", "Bm7/A", "Gmaj7", "Gm6", "D/F#", "E7sus4"]
CH = {
    "芽": ["Gmaj7", "A6", "Bm7", "Bm7", "Gmaj7", "A6", "Bm7", "A7sus4"],
    "A1": VERSE + ["Dmaj7", "Dmaj7/C#", "Gmaj7", "E7sus4"],
    "B1": ["Em9", "F#m7", "Gmaj7", "A7sus4", "Em9", "F#m7", "G6", "A"],
    "サビ1": HOOK + TAIL,
    "間": ["Bbmaj7", "Bbmaj7", "Gmaj7", "A7sus4"],
    "A2": VERSE + ["Em9", "F#m7", "Gmaj7", "A7sus4"],
    "サビ2": HOOK + TAIL,
    "散る": ["Bmadd9", "Gmaj7", "D/F#", "Em9", "Bm", "Cmaj7", "G", "F#7sus4", "Bm", "Gmaj7", "Em9", "F#7"],
    "積む": ["Gmaj7", "A", "Bm7", "Bm7/A", "Gmaj7", "A6", "B7sus4", "B7"],
    "サビ3": ["Amaj9", "B6", "G#m7", "C#m9", "Amaj9", "B/D#", "E/G#", "Cmaj7", "Amaj9", "B6", "C#m9", "C#m9", "Amaj9", "B6", "C#m9", "Amaj9"],
    "葉桜": ["Amaj7", "Amaj7", "B6", "C#m7", "Amaj9", "Eadd9"],
}
KIND = {"芽": "intro", "A1": "verse", "B1": "pre", "サビ1": "chorus", "間": "break", "A2": "verse", "サビ2": "chorus", "散る": "bridge",
        "積む": "pre", "サビ3": "chorus", "葉桜": "outro"}
SC = list(CH)
for n in SC: S.scene(n, len(CH[n]), KIND[n], CH[n])
S.plain_scenes = tuple(SC)
D = S.drumkit(); NO = "." * 16; LY = Lyrics(S)
DMAJ = {2, 4, 6, 7, 9, 11, 1}; BMIN = DMAJ | {10}; EMAJ = {4, 6, 8, 9, 11, 1, 3}
SCALE = {n: (EMAJ if n in ("サビ3", "葉桜") else BMIN if n == "散る" else DMAJ) for n in SC}

def T(s, k):
    """旋律の文字列を半音 k だけ動かす"""
    out = []
    for x in s.split():
        if x.startswith("R"): out.append(x); continue
        m = _re.match(r"([A-G][#b]?\d)(:.*)", x); out.append(tr(m[1], k) + m[2])
    return " ".join(out)

# ================= 旋律（一から作った。0417 からは「下りてから跳ね上がる」形だけ）=================
M_HOOK = ["R:0.5 B4:0.5 D5:0.5 G5:1.25! F#5:0.25 E5:0.5 F#5:0.5",
          "E5:1.5 R:0.5 C#5:0.5 E5:0.5 A5:1!",                       # 跳ね上がる（0417 の形）
          "A5:0.75 F#5:0.25 E5:0.5 C#5:0.5 E5:1.5 R:0.5",
          "D5:0.5 C#5:0.5 B4:2 R:0.5 F#5:0.5",
          "G5:0.75! F#5:0.25 E5:0.5 D5:0.5 R:0.5 B4:0.5 D5:0.5 G5:0.5",
          "A5:1.5 G5:0.25 F#5:0.25 E5:1 C#5:1",
          "D5:0.5 E5:0.5 F#5:0.5 A5:0.5 B5:1.5! A5:0.5",                 # いちばん高い所
          "A5:2 F5:1 D5:1"]                                               # 借りてきた和音（B♭maj7）の F
M_TAIL = ["G5:0.75 F#5:0.25 E5:1 D5:1 E5:1",
          "C#5:0.5 D5:0.5 E5:0.5 A5:2.5",
          "R:0.5 B4:0.5 D5:0.5 F#5:0.5 E5:1 D5:0.5 C#5:0.5",
          "B4:3 R:1"]
M_VERSE = ["R:1 F#4:0.5 A4:0.5 B4:0.75 A4:0.25 F#4:1",
           "R:0.5 E4:0.5 F#4:0.5 A4:0.5 C#5:1.5 R:0.5",
           "B4:0.75 A4:0.25 F#4:0.5 D4:0.5 R:0.5 D4:0.25 E4:0.25 F#4:1",
           "E4:2 R:2",
           "R:1 B4:0.5 D5:0.5 F#5:0.75 E5:0.25 D5:1",
           "R:0.5 Bb4:0.5 D5:0.5 E5:0.5 D5:1 Bb4:1",
           "A4:0.75 F#4:0.25 A4:0.5 D5:1.5 R:0.5 C#5:0.25 B4:0.25",
           "B4:1 A4:3"]
M_VERSE2 = ["R:1 A4:0.5 B4:0.5 D5:0.75 B4:0.25 A4:1",
            "R:0.5 F#4:0.5 A4:0.5 C#5:0.5 E5:1.5 R:0.5",
            "A4:0.5 B4:0.5 D5:0.5 F#5:0.5 E5:1.5 R:0.5",
            "E5:0.5 D5:0.5 B4:1 A4:2"]
M_B = ["G4:0.5 B4:0.5 E5:1 R:0.5 D5:0.5 B4:1",
       "A4:0.5 C#5:0.5 F#5:1 R:0.5 E5:0.5 C#5:1",
       "B4:0.5 D5:0.5 G5:1 R:0.5 F#5:0.5 D5:1",
       "E5:3 R:1",
       "G5:0.75 E5:0.25 B4:1 R:0.5 G5:0.5 F#5:0.5 E5:0.5",
       "F#5:0.75 C#5:0.25 A4:1 R:0.5 F#5:0.5 E5:0.5 D5:0.5",
       "E5:0.5 D5:0.5 B4:0.5 G4:0.5 B4:0.5 D5:0.5 G5:1",
       "A5:2.5 R:1.5"]
M_CHIRU = ["F#5:3 E5:0.5 D5:0.5", "B4:2 R:1 D5:0.5 E5:0.5", "F#5:1.5 A5:1.5 G5:0.5 F#5:0.5", "E5:4",
           "R:0.5 D5:0.5 F#5:0.5 B5:2.5", "B5:1 G5:1 E5:2", "D5:1 E5:0.5 G5:0.5 B5:2", "B5:1 F#5:0.5 E5:0.5 C#5:2",
           "D5:0.5 C#5:0.5 B4:3", "R:2 G5:1 F#5:1", "E5:1.5 F#5:0.5 G5:1 B5:1", "A#5:1.5 F#5:0.5 E5:1 C#5:1"]
M_TSUMU = ["R:0.5 B4:0.5 D5:0.5 G5:1.25 F#5:0.25 E5:1", "R:0.5 C#5:0.5 E5:0.5 A5:1.25 G5:0.25 F#5:1",
           "R:0.5 D5:0.5 F#5:0.5 B5:1.25 A5:0.25 F#5:1", "A5:0.5 F#5:0.5 D5:0.5 B4:0.5 D5:1 F#5:1",
           "G5:1 G5:0.5 A5:0.5 B5:2", "A5:1 A5:0.5 B5:0.5 C#6:2", "B5:2 R:1 E5:1", "D#5:0.5 F#5:0.5 A5:0.5 B5:2.5"]
M_END3 = ["A5:0.75 G#5:0.25 F#5:1 E5:1 F#5:1", "D#5:0.5 E5:0.5 F#5:0.5 B5:2.5", "R:0.5 C#5:0.5 E5:0.5 G#5:0.5 F#5:1 E5:1", "E5:4"]
MEL = {"A1": M_VERSE + [M_VERSE2[0], M_VERSE2[1], M_VERSE2[2], M_VERSE2[3]],
       "B1": M_B, "サビ1": M_HOOK + M_TAIL, "A2": [M_VERSE2[0], M_VERSE2[1]] + M_VERSE[2:] + [M_B[0], M_B[1], M_B[2], M_B[7]],
       "サビ2": M_HOOK + M_TAIL, "積む": M_TSUMU, "サビ3": [T(x, 2) for x in M_HOOK + M_TAIL[:3]] + ["C#5:2 R:0.5 E5:0.5 G#5:0.5 B5:0.5"] + M_END3}
MOTIF = ["R:0.5 B4:0.5 D5:0.5 G5:1.25 F#5:0.25 E5:1", "R:0.5 C#5:0.5 E5:0.5 A5:2.5"]        # 鈴の動機（サビの頭）

# ================= 楽器 =================
LP = lambda f: {"type": "filter", "kind": "lowpass", "freq": f, "q": 0.6}
LEAD = S.track("主役（まるいシンセ）", "lead", patch="picoLeadRound", volume=0.08, mono=True, pan=0.0, reverb=0.26,
               fx=[LP(4300), {"type": "eq", "low": 0, "mid": 1, "midHz": 1800, "high": -2}, {"type": "pingpong", "beats": 0.75, "mix": 0.13, "feedback": 0.25}])   # v11: +6dB で高域が中域を上回ったので、高域を丸める
LG = S.track("リードギター（散る・サビ3）", "guitar", **lead_gtr_spec(0.1, 0.0))
BELL = S.track("鈴（動機）", "bell", patch="glockenspiel", volume=0.012, pan=0.15, reverb=0.45, fx=[LP(5000), {"type": "pingpong", "beats": 1.5, "mix": 0.22, "feedback": 0.3}])   # v9: トイピアノ（Surge）は volume も gainDb も効かず、主役より 6dB 大きかったので、鉄琴に
BASS = S.track("指弾きのベース", "bass", **{**rock_bass_spec(0.21), "ampDrive": 0.22})
CL = [S.track(f"Lギター（クリーン）{i + 1}弦め", "guitar", **clean_gtr_spec(0.07, -0.55)) for i in range(6)]
CR = [S.track(f"Rギター（クリーン）{i + 1}弦め", "guitar", **clean_gtr_spec(0.07, 0.55)) for i in range(6)]
GSP = lambda v, pn: {**{k: v_ for k, v_ in rock_gtr_spec(v, pn).items() if k != "guitarTone"}, "sustain": 3.0, "release": 0.9}
DL_ = [S.track(f"Lギター（壁）{i + 1}弦め", "distGuitar", **GSP(0.07, -0.7)) for i in range(6)]
DR_ = [S.track(f"Rギター（壁）{i + 1}弦め", "distGuitar", **GSP(0.067, 0.7)) for i in range(6)]
SCL_, SCR_, SDL, SDR = G2.Strummer(CL, S, 41), G2.Strummer(CR, S, 42), G2.Strummer(DL_, S, 43), G2.Strummer(DR_, S, 44)
for _st in (SDL, SDR): _st.gap = 0.0
PNL = S.track("ピアノ（左手）", "piano", volume=0.055, pan=-0.08, reverb=0.3)
PNR = [S.track(f"ピアノ（右手）{i + 1}", "piano", volume=0.045, pan=0.04, reverb=0.32) for i in range(3)]   # 3本とも同じ設定（チャンネルを15に収めて、パート別に測れるように）
PAD = [S.track(f"うしろの広がり{i + 1}", "pad", patch="surgePadCrystals", volume=0.016, pan=0.0, reverb=0.45, fx=[LP(4200)]) for i in range(3)]
SWL = S.track("逆回しのふくらみ", "pad", patch="kfbReverseSwell", volume=0.03, pan=0.0, reverb=0.4)
class _NoImp:                                                                  # v7: インパクトはやめた（チャンネルを 15 に収めて、パート別に測れるように。入りはクラッシュで足りる）
    def bar(self, *a, **k): pass
IMP = _NoImp()

def simple(ch):
    m = _re.match(r"([A-G][#b]?)(.*)", ch.split("/")[0]); r, rest = m[1], m[2]
    return r + ("sus4" if "sus4" in rest else "m" if (rest.startswith("m") and not rest.startswith("maj")) else "")
def shape_open(b):
    c = simple(S.chords[b]); return G2.open_shape(c) or G2.low_shape(c, with_third=True)
TRI = [None]
def wall(b, pl, pr):
    c = simple(S.chords[b]); lo = G2.low_shape(c, with_third=True); TRI[0] = G2.triad(c, TRI[0], top_lo=64, top_hi=72, groups=((2, 3, 4), (3, 4, 5)))
    SDL.bar(b, pl, lo); SDR.bar(b, pr, TRI[0])
def held(trs, b, c, s):
    v = sorted(voice(S.chords[b], c, len(trs)))
    for j, t in enumerate(trs): t.bar(b, s.replace("?", N(v[j])))
def bline(b, pat, steps, lo=28):
    """ベース: 分数和音は下の音を根にして、音階の上を歩く"""
    ch = S.chords[b]; bn = ch.split("/")[1] if "/" in ch else root(ch); r = lo + ((PCX[bn] - lo) % 12)
    cp = {x % 12 for x in voice(ch, 60, 4)}; sc = SCALE[S.scene_of(b)[0]]
    ok = {pc for pc in sc if pc in cp or not any((pc - c) % 12 in (1, 11) for c in cp)} | cp | {r % 12}
    L = [m for m in range(r - 12, r + 25) if m % 12 in ok]; z = L.index(r)
    st = steps.split(); n = pat.count("x") + pat.count("X")
    seq = [L[z - 1] if x == "a" else L[z - 2] if x == "b" else L[z + int(x)] for x in (st * 16)[:n]]
    it = iter(seq); BASS.bar(b, grid(pat, lambda i: next(it)))
BV = (("x-------x-----x-", "0 4 2"), ("x-----x---x-----", "0 0 4"), ("x-------x---x---", "0 2 4"), ("x-----x-------x-", "0 4 a"))
BC = (("x-x---x-x-x---x-", "0 0 4 0 7 4"), ("x---x-x---x-x-x-", "0 4 5 7 6 4"), ("x-x---x-x---x-x-", "0 0 2 4 2 0"), ("x---x-x---x-x---", "0 7 6 4 2"))
BB = (("x-x-x-x-x-x-x-x-", "0 0 4 0 0 0 4 0"), ("x-x-x-x-x-x-x-x-", "0 0 2 0 0 0 a 0"))

# ---- ドラム（場面ごとの型。キックとスネアは o＝ゴースト）----
GV = {"half": [dict(k="X.........x.....", s="........X.....o.", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...x.....", s="...o....X.......", h="x.x.x.x.x.x.x.xO")],
      "soft": [dict(k="X.......x.......", s=NO, h="x...x...x...x..."), dict(k="X.........x.....", s=NO, h="x...x...x.x.x...")],
      "ride": [dict(k="X.....x...x.....", s="....X.......X...", h=NO, c="r.r.u.r.r.r.u.r."), dict(k="X.....x.....x...", s="....X..o....X.o.", h=NO, c="r.r.u.r.r.r.u.r.")],
      "rock": [dict(k="X.....x.X.x.....", s="....X.......X...", h="x.x.x.x.x.x.x.x."), dict(k="X.....x...x.X...", s="....X..o....X...", h="x.x.x.x.x.x.x.xO")],
      "rock16": [dict(k="X.....x.X.x.....", s="....X.......X...", h="xxx.xxx.xxx.xxx."), dict(k="X.....x...x.X.x.", s="....X..o....X...", h="xxx.xxx.xxx.xxO.")],
      "floor": [dict(k="X.......X.......", s=NO, h=NO, t="4...4...4...4..."), dict(k="X.........X.....", s=NO, h=NO, t="4...4...4...44..")]}
TR = _rnd.Random(417); LIB = Library(seed=4171)
FILL4 = ["SS1K", "1K2K", "SK4K", "K2K4"]; FILL8 = ["SK1K2K44", "S1S2K4K4", "SSK1K2K4", "1122K4SN"]
def put_lin(bar, seq):
    st = 16 - len(seq); L = {k: list(bar.get(k, NO)) for k in "kshtc"}
    for j, ch in enumerate(seq):
        p = st + j
        for k in "kshtc": L[k][p] = "."
        if ch == "S": L["s"][p] = "X" if j == 0 else "x"
        elif ch == "K": L["k"][p] = "x"
        elif ch == "N": L["c"][p] = "N"; L["k"][p] = "X"
        else: L["t"][p] = ch
    for k in "kshtc": bar[k] = "".join(L[k])
def drum(b, kind, i=0, fill=None, crash_=False):
    g = GV[kind][i % 2]; bar = {"k": g["k"], "s": g["s"], "h": g["h"], "t": g.get("t", NO), "c": g.get("c", NO)}
    if fill == "4": put_lin(bar, TR.choice(FILL4))
    elif fill == "8": put_lin(bar, TR.choice(FILL8))
    elif fill == "gmd":
        f = LIB.gmd_fill_bar(bpm=92, energy=(0.5, 1.0))
        if f: bar.update({k: f[k] for k in "kshtc"})
        else: put_lin(bar, TR.choice(FILL8))
    if crash_: bar["c"] = "C" + bar["c"][1:]; bar["h"] = "." + bar["h"][1:]
    put_bar(D, b, bar)

# ================= 場面ごと =================
ARP_V = ("0-2-3-1-4-3-2-3-", "0-3-2-4-3-1-4-2-")
ARP_C = ("0-1-2-3-4-3-2-1-", "0-2-1-3-2-4-3-5-")
for b in range(S.nb):
    n, i, L, kd = S.scene_of(b); last = i == L - 1
    if n in MEL: LEAD.bar(b, MEL[n][i])
    if n == "芽":                                    # ベースが1人で動機 → 鈴が答える → クリーンギターとハイハットが入る
        if i < 4:
            BASS.bar(b, ["R:0.5 B2:0.5 D3:0.5 G3:1.25 F#3:0.25 E3:1", "R:0.5 C#3:0.5 E3:0.5 A3:2.5", "B2:1.5 F#2:0.5 A2:1 D3:1", "B2:3 R:1"][i])
            if i >= 2: BELL.bar(b, MOTIF[i - 2])
            held(PAD, b, 62, "?:4")                                      # 2026-12-05 v5: 最初の4秒が -10.9dB だったので、うすい広がりを敷く
            if i == 0: SWL.bar(b, "C4:4")
        else:
            SCR_.arp(b, ARP_V[i % 2], shape_open(b)); bline(b, *BV[i % 4]); drum(b, "soft", i, fill="4" if last else None)
            if i == 6: SWL.bar(b, "C4:8")
            if i >= 6: BELL.bar(b, MOTIF[i - 6])
    elif kd == "verse":                              # A: 分散和音（右）。A2 は左も入り、ピアノの両手
        SCR_.arp(b, ARP_V[i % 2], shape_open(b))
        if n == "A2" or i >= 8: SCL_.arp(b, ("0---2---1---3---", "0---3---2---1---")[i % 2], shape_open(b))
        drum(b, "soft" if (n == "A1" and i < 4) else "half", i, fill="4" if i % 4 == 3 and not last else ("8" if last else None))
        bline(b, *BV[i % 4]) if i < 8 or n == "A1" else bline(b, *BC[i % 4])
        if n == "A2":
            PNL.bar(b, f"{N(low_root(S.chords[b], 38))}:1.5 {N(low_root(S.chords[b], 38) + 12)}:2.5,")
            held(PNR, b, 66, "R:1 ?:0.5, ?:2.5,")
        if n == "A2" and i >= 8: held(PAD, b, 64, "?:4")
    elif kd == "pre" and n == "B1":                  # B: ライドで上がる。後半から壁のギター
        drum(b, "ride", i, fill="gmd" if last else ("4" if i == 3 else None), crash_=i == 0)
        SCR_.arp(b, ARP_C[i % 2], shape_open(b)); held(PAD, b, 64, "?:4")
        if i >= 4: wall(b, "D-------D-------", "D-------D---D-u-")
        bline(b, *BC[i % 4]) if i < 6 else bline(b, *BB[i % 2])
        if i == 6: SWL.bar(b, "C4:8")
    elif kd == "chorus":                             # サビ: 全員。左右の壁＋右の分散和音＋鈴の合いの手
        big = n == "サビ3"
        wall(b, ("D-u-D-u-D-U-d-u-", "D---D-U-D-u-d-U-")[i % 2], ("D-U-d-u-D-U-d-u-", "D-u-D-U---U-D-U-")[i % 2])
        SCR_.arp(b, ARP_C[i % 2], shape_open(b)); held(PAD, b, 66, "?:4")
        drum(b, "rock16" if (big and i >= 8) else "rock", i, fill=("gmd" if last else "4" if i % 4 == 3 else None), crash_=i % 4 == 0)
        bline(b, *BC[i % 4])
        if i == 0: IMP.bar(b, "C2:4")
        if i % 4 == 3 and not last: BELL.bar(b, "R:2 " + ("F#5:0.5 A5:0.5 B5:1" if not big else "G#5:0.5 B5:0.5 C#6:1"))
        if big: LG.bar(b, T(MEL[n][i], -12))                               # サビ3: リードギターが1オクターブ下で一緒に（v5: 最後まで）
        if big and i == 12: IMP.bar(b, "C2:4")
    elif n == "間":                                  # 太鼓が止まり、鈴と借りた和音だけ。最後にタムで戻る
        held(PAD, b, 62, "?:4"); BELL.bar(b, (MOTIF[0], T(MOTIF[1], 1) if False else "R:0.5 D5:0.5 F5:0.5 A5:2.5", "R:4", "R:4")[i])
        if i == 2: SWL.bar(b, "C4:8")
        if i >= 2: SCR_.arp(b, "0-1-2-3-4-5-4-3-", shape_open(b)); bline(b, "x---------------", "0")
        if i == 3: drum(b, "floor", 1, fill="8")
        if i == 0: BASS.bar(b, "A#1:4")
    elif n == "散る":                                # 散る: 最初の4小節はギターとピアノだけ。ライドとフロアで歩く
        LG.bar(b, M_CHIRU[i])
        PNL.bar(b, f"{N(low_root(S.chords[b], 35))}:4,")
        held(PNR, b, 64, "R:0.5 ?:3.5,")
        SCL_.arp(b, ("0---1---2---3---", "0---2---3---4---")[i % 2], shape_open(b))
        if i >= 4: drum(b, "ride", i, fill="4" if i % 4 == 3 else None); bline(b, *(("x-------x-------", "0 4"), ("x-----------x---", "0 2"))[i % 2])
        elif i == 3: bline(b, "x---------------", "0"); SWL.bar(b, "C4:4")
        held(PAD, b, 62, "?:4") if i >= 8 else None
    elif n == "積む":                                # 積む: フロアタム → 8分 → スネアの連打。全員が少しずつ
        drum(b, "floor" if i < 4 else "rock", i, fill=("8" if i == 3 else None), crash_=i == 4)
        if i == 6: put_bar(D, b, dict(k="X...X...X...X...", s="..x...x.x.x.xxxx", h=NO, t=NO, c=NO))
        if i == 7: put_bar(D, b, dict(k="X...X...X.X.X...", s="xxxxxxxxXxXxXXXX", h=NO, t=NO, c=NO))
        SCR_.arp(b, ARP_C[i % 2], shape_open(b))
        if i >= 4: wall(b, "D-u-D-u-D-u-D-u-", "D-U-d-u-D-U-d-u-")
        bline(b, *(("x---x---x---x---", "0 0 0 0") if i < 4 else BB[i % 2])); held(PAD, b, 64, "?:4")
        if i == 6: SWL.bar(b, "C4:8")
    elif n == "葉桜":                                # 葉桜: 鈴と動機だけ。最後はのこる和音
        BELL.bar(b, [T(MOTIF[0], 2), T(MOTIF[1], 2), "R:4", "R:4", "R:0.5 C#5:0.5 E5:0.5 G#5:2.5", "B4:4"][i])
        SCR_.arp(b, ("0---2---1---3---", "0-------2-------")[i % 2] if i < 5 else "0-1-2-3-4-------", shape_open(b))
        held(PAD, b, 64, "?:4")
        if i < 4: BASS.bar(b, ["R:0.5 C#3:0.5 E3:0.5 A3:1.25 G#3:0.25 F#3:1", "R:0.5 D#3:0.5 F#3:0.5 B3:2.5", "B2:4", "C#3:4"][i])
        else: BASS.bar(b, ["A2:4", "E2:4"][i - 4])
        if i == 5: PNL.bar(b, "E2:4,"); held(PNR, b, 68, "?:4,")
for _st in (SCL_, SCR_, SDL, SDR): _st.end(min(S.nb, (_st.last or 0) + 1))
S.fade_out = 0                                                      # v5: フェードで急に下がっていたので、和音を自然に鳴らしきる
S.desc = ("仮: 人間の打ち込み（4/17）のサビの「下りてから跳ね上がる」形だけをもらい、一から作り直したポストロック寄りのギターポップ（インスト）。"
          "92・ニ長調→サビ3でホ長調。桜が散ったあとの朝に、もう一度歩き出す物語。")
V = Voice(S, vol=0.1, delay=0.0, bright=0.0, patch="kfbSineLead", low=False)
finish(S, LY, V, 0, flat=True)
from vt3x_lib import load, save, final_gain
path = _sys.argv[1]
js = load(path); [st.velocity(js) for st in (SCL_, SCR_, SDL, SDR)]; save(path, js)
final_gain(path, {"芽": 3.2, "A1": 1.6, "B1": 0.9, "サビ1": 1.6, "間": 1.2, "A2": 0.8, "サビ2": 1.9, "散る": 1.5, "積む": 1.4, "サビ3": 2.3, "葉桜": 1.6})
js = load(path); drum_center(js); js["human"] = 0.4; js["guitarWobble"] = False; js["diGuitar"] = "emily"; js["swing16"] = 0.0; js["grooveFeel"] = "laid"
js.setdefault("drumMix", {}).setdefault("kick", {})["level"] = 0.85
MIXDB = {"主役": 6, "リードギター": -4, "鈴": -6, "クリーン": -2, "（壁）": -3, "ピアノ": -2, "うしろの広がり": -4, "逆回し": -2}   # ミックスダウン（dB。v9 で測り直した）
for p_ in js["parts"]:
    for k_, v_ in MIXDB.items():
        if k_ in p_["role"]: p_["gainDb"] = round(p_.get("gainDb", 0) + v_, 2)
for p_ in js["parts"]: p_["notes"] = " ".join(x for x in p_.get("notes", "").split() if not _re.match(r"^R:0(\.0*)?$", x))
js["parts"] = [p_ for p_ in js["parts"] if p_.get("notes", "").replace("R:", "").strip() and p_.get("patch") != "kfbSineLead"]
save(path, js)
